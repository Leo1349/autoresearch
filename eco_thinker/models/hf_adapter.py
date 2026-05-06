from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Sequence

from eco_thinker.budgets.base import BudgetSpec
from eco_thinker.models.base import GenerationResult, PrefillResult


def _load_hf_dependencies() -> tuple[Any, Any, Any]:
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as exc:  # pragma: no cover - depends on optional stack
        raise RuntimeError(
            "Hugging Face dependencies are missing. Install a GPU-compatible torch, "
            "transformers, and datasets before using HFCausalLMAdapter."
        ) from exc
    return torch, AutoModelForCausalLM, AutoTokenizer


def _extract_token_log_probs(
    *,
    torch_module: Any,
    tokenizer: Any,
    outputs: Any,
    generated_ids: Any,
) -> list[list[float]]:
    score_steps = tuple(getattr(outputs, "scores", ()) or ())
    row_count = int(generated_ids.shape[0]) if generated_ids is not None else 0
    if not score_steps or row_count == 0:
        return [[] for _ in range(row_count)]

    special_token_ids = {
        int(token_id)
        for token_id in getattr(tokenizer, "all_special_ids", []) or []
        if token_id is not None
    }
    token_log_probs: list[list[float]] = [[] for _ in range(row_count)]
    max_steps = min(len(score_steps), int(generated_ids.shape[1]))

    for step in range(max_steps):
        step_scores = score_steps[step]
        if step_scores is None:
            continue
        step_log_probs = torch_module.log_softmax(step_scores, dim=-1)
        step_token_ids = generated_ids[:, step]
        gathered = step_log_probs.gather(-1, step_token_ids.unsqueeze(-1)).squeeze(-1)
        for row in range(row_count):
            token_id = int(step_token_ids[row].item())
            if token_id in special_token_ids:
                continue
            token_log_probs[row].append(float(gathered[row].item()))
    return token_log_probs


@dataclass
class HFCausalLMAdapter:
    """Minimal HF adapter for the first shift-aware routing prototype."""

    model: Any
    tokenizer: Any
    device: str = "cpu"

    @classmethod
    def from_pretrained(
        cls,
        *,
        model_name: str,
        device: str = "cpu",
        trust_remote_code: bool = False,
        torch_dtype: str | None = None,
    ) -> "HFCausalLMAdapter":
        torch, AutoModelForCausalLM, AutoTokenizer = _load_hf_dependencies()

        tokenizer = AutoTokenizer.from_pretrained(
            model_name,
            trust_remote_code=trust_remote_code,
        )
        tokenizer.padding_side = "left"
        if tokenizer.pad_token_id is None and tokenizer.eos_token is not None:
            tokenizer.pad_token = tokenizer.eos_token

        model_kwargs: dict[str, Any] = {"trust_remote_code": trust_remote_code}
        if torch_dtype:
            model_kwargs["torch_dtype"] = getattr(torch, torch_dtype)

        model = AutoModelForCausalLM.from_pretrained(model_name, **model_kwargs)
        model.eval()
        model.to(device)
        return cls(model=model, tokenizer=tokenizer, device=device)

    def prefill(self, *, prompts: Sequence[str]) -> PrefillResult:
        """Run a public forward pass and keep the last valid prompt token state."""

        torch, _, _ = _load_hf_dependencies()
        if not prompts:
            return PrefillResult(hidden_size=0)

        encoded = self.tokenizer(
            list(prompts),
            return_tensors="pt",
            padding=True,
            truncation=True,
        )
        encoded = {key: value.to(self.model.device) for key, value in encoded.items()}
        base_model = self.model.get_submodule(self.model.base_model_prefix)

        with torch.no_grad():
            outputs = base_model(
                input_ids=encoded["input_ids"],
                attention_mask=encoded["attention_mask"],
                use_cache=True,
                output_hidden_states=True,
                return_dict=True,
            )
            batch_size = encoded["input_ids"].size(0)
            last_index = (
                encoded["attention_mask"].size(1)
                - 1
                - encoded["attention_mask"].flip(-1).argmax(-1)
            )
            rows = torch.arange(batch_size, device=encoded["input_ids"].device)
            last_hidden = outputs.last_hidden_state[rows, last_index]

        return PrefillResult(
            hidden_size=int(last_hidden.shape[-1]),
            vectors=last_hidden.detach().cpu().tolist(),
            metadata={"batch_size": batch_size},
        )

    def generate(self, *, prompt: str, budget: BudgetSpec) -> GenerationResult:
        """Run one public generate() call for one prompt."""

        result = self.generate_many(
            prompt=prompt,
            budget=budget,
            num_generations=1,
        )
        return result[0]

    def generate_many(
        self,
        *,
        prompt: str,
        budget: BudgetSpec,
        num_generations: int | None = None,
    ) -> list[GenerationResult]:
        """Decode one or more candidates under the requested budget."""

        torch, _, _ = _load_hf_dependencies()

        encoded = self.tokenizer(prompt, return_tensors="pt")
        encoded = {key: value.to(self.model.device) for key, value in encoded.items()}
        prompt_length = encoded["input_ids"].shape[1]
        requested = num_generations or budget.num_samples

        generation_kwargs: dict[str, Any] = {
            "max_new_tokens": budget.max_new_tokens,
            "do_sample": budget.do_sample,
            "use_cache": True,
            "return_dict_in_generate": True,
            "output_scores": True,
            "num_return_sequences": requested if budget.do_sample else 1,
            "pad_token_id": self.tokenizer.pad_token_id,
            "eos_token_id": self.tokenizer.eos_token_id,
            # Some newer open-weight models can emit invalid logits under
            # sampling; keep generation numerically stable rather than letting
            # multinomial fail with a device-side assert.
            "renormalize_logits": True,
            "remove_invalid_values": True,
        }
        if budget.do_sample:
            generation_kwargs["temperature"] = budget.temperature
        if budget.stop_strings:
            generation_kwargs["stop_strings"] = list(budget.stop_strings)
            generation_kwargs["tokenizer"] = self.tokenizer

        with torch.no_grad():
            outputs = self.model.generate(**encoded, **generation_kwargs)

        generated_ids = outputs.sequences[:, prompt_length:]
        texts = self.tokenizer.batch_decode(generated_ids, skip_special_tokens=True)
        token_log_probs = _extract_token_log_probs(
            torch_module=torch,
            tokenizer=self.tokenizer,
            outputs=outputs,
            generated_ids=generated_ids,
        )

        results: list[GenerationResult] = []
        for row, text in enumerate(texts):
            completion_tokens = int(generated_ids[row].numel())
            row_log_probs = token_log_probs[row] if row < len(token_log_probs) else []
            results.append(
                GenerationResult(
                    text=text.strip(),
                    prompt_tokens=prompt_length,
                    completion_tokens=completion_tokens,
                    scores=tuple(row_log_probs),
                    log_prob=float(sum(row_log_probs) / len(row_log_probs)) if row_log_probs else 0.0,
                    metadata={
                        "budget": budget.level.value,
                        "prompt_style": budget.prompt_style,
                        "num_generations": requested,
                    },
                )
            )
        return results

    def score_continuations(
        self,
        *,
        prompt: str,
        continuations: Sequence[str],
    ) -> list[dict[str, Any]]:
        """Score fixed continuations under the causal LM without generation."""

        torch, _, _ = _load_hf_dependencies()
        prompt_encoded = self.tokenizer(prompt, return_tensors="pt")
        prompt_ids = prompt_encoded["input_ids"].to(self.model.device)
        prompt_length = int(prompt_ids.shape[1])

        scored: list[dict[str, Any]] = []
        for continuation in continuations:
            continuation_encoded = self.tokenizer(
                continuation,
                return_tensors="pt",
                add_special_tokens=False,
            )
            continuation_ids = continuation_encoded["input_ids"].to(self.model.device)
            continuation_length = int(continuation_ids.shape[1])
            if continuation_length == 0:
                scored.append(
                    {
                        "continuation": continuation,
                        "token_count": 0,
                        "log_prob_sum": 0.0,
                        "log_prob_mean": 0.0,
                        "token_log_probs": [],
                    }
                )
                continue

            input_ids = torch.cat([prompt_ids, continuation_ids], dim=-1)
            attention_mask = torch.ones_like(input_ids, device=input_ids.device)

            with torch.no_grad():
                outputs = self.model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    use_cache=False,
                    return_dict=True,
                )

            target_ids = input_ids[:, prompt_length:]
            prediction_logits = outputs.logits[:, prompt_length - 1 : -1, :]
            token_log_probs_tensor = torch.log_softmax(prediction_logits, dim=-1)
            gathered = token_log_probs_tensor.gather(
                -1,
                target_ids.unsqueeze(-1),
            ).squeeze(0).squeeze(-1)
            token_log_probs = [float(value) for value in gathered.detach().cpu().tolist()]
            log_prob_sum = float(sum(token_log_probs))
            scored.append(
                {
                    "continuation": continuation,
                    "token_count": continuation_length,
                    "log_prob_sum": log_prob_sum,
                    "log_prob_mean": (
                        log_prob_sum / continuation_length if continuation_length else 0.0
                    ),
                    "token_log_probs": token_log_probs,
                }
            )
        return scored

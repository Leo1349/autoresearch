from __future__ import annotations

from eco_thinker.records import EnvironmentSpec


DEFAULT_ENVIRONMENTS: dict[str, EnvironmentSpec] = {
    "S1": EnvironmentSpec(
        name="S1",
        model="meta-llama/Meta-Llama-3-8B-Instruct",
        task_name="eco_gsm8k_direct",
        prompt_template="Direct",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "source",
            "source_quality": "control_b0",
            "budget_profile": "b0_control",
            "family": "llama3_8b",
        },
    ),
    "S2": EnvironmentSpec(
        name="S2",
        model="meta-llama/Meta-Llama-3-8B-Instruct",
        task_name="eco_gsm8k_short_cot",
        prompt_template="Short-CoT",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "source",
            "source_quality": "positive_b1",
            "budget_profile": "b1_positive",
            "family": "llama3_8b",
        },
    ),
    "T1": EnvironmentSpec(
        name="T1",
        model="meta-llama/Meta-Llama-3-8B-Instruct",
        task_name="eco_gsm8k_structured_cot",
        prompt_template="Structured-CoT",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "prompt",
            "target_type": "b0_fallback",
            "target_group": "prompt_failure",
            "budget_profile": "b0_fallback",
            "family": "llama3_8b",
        },
    ),
    "T2": EnvironmentSpec(
        name="T2",
        model="meta-llama/Meta-Llama-3-8B-Instruct",
        task_name="eco_math500_direct",
        prompt_template="Direct",
        domain="MATH-500",
        answer_format="boxed / numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "domain",
            "target_type": "b0_fallback",
            "target_group": "domain_control",
            "budget_profile": "b0_fallback",
            "family": "llama3_8b",
        },
    ),
    "T4": EnvironmentSpec(
        name="T4",
        model="Qwen/Qwen2.5-7B-Instruct",
        task_name="eco_gsm8k_direct",
        prompt_template="Direct",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "model",
            "target_type": "b1_capture",
            "target_group": "positive_transfer",
            "budget_profile": "b1_capture",
            "family": "qwen25_7b",
        },
    ),
    "T5": EnvironmentSpec(
        name="T5",
        model="Qwen/Qwen2.5-7B-Instruct",
        task_name="eco_gsm8k_structured_cot",
        prompt_template="Structured-CoT",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "model+prompt",
            "target_type": "b0_fallback",
            "target_group": "prompt_failure",
            "budget_profile": "b0_fallback",
            "family": "qwen25_7b",
        },
    ),
    "T6": EnvironmentSpec(
        name="T6",
        model="mistralai/Mistral-7B-Instruct-v0.3",
        task_name="eco_gsm8k_direct",
        prompt_template="Direct",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "model_cross_family",
            "target_type": "b0_fallback",
            "target_group": "cross_family_conservative",
            "budget_profile": "b0_fallback",
            "family": "mistral_7b",
        },
    ),
    "T7": EnvironmentSpec(
        name="T7",
        model="mistralai/Mistral-7B-Instruct-v0.3",
        task_name="eco_gsm8k_structured_cot",
        prompt_template="Structured-CoT",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "model_cross_family+prompt",
            "target_type": "b0_fallback",
            "target_group": "cross_family_conservative",
            "budget_profile": "b0_fallback",
            "family": "mistral_7b",
        },
    ),
    "T8": EnvironmentSpec(
        name="T8",
        model="Qwen/Qwen2.5-1.5B-Instruct",
        task_name="eco_gsm8k_direct",
        prompt_template="Direct",
        domain="GSM8K",
        answer_format="numeric",
        metadata={
            "shift_role": "target",
            "shift_type": "model",
            "target_type": "b1_capture_hypothesis",
            "target_group": "low_capacity_probe",
            "budget_profile": "to_verify",
            "family": "qwen25_15b",
        },
    ),
}

PILOT_ENVIRONMENTS = ("S1", "S2", "T1", "T2", "T4", "T5", "T6", "T7", "T8")


def list_environment_names() -> tuple[str, ...]:
    """Return the registered environment names."""

    return tuple(DEFAULT_ENVIRONMENTS.keys())


def get_environment(name: str) -> EnvironmentSpec:
    """Return one environment spec by name."""

    return DEFAULT_ENVIRONMENTS[name]

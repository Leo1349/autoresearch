"""Model adapters and generation result wrappers."""

from .base import GenerationResult, ModelAdapter, PrefillResult
from .hf_adapter import HFCausalLMAdapter

__all__ = [
    "GenerationResult",
    "ModelAdapter",
    "PrefillResult",
    "HFCausalLMAdapter",
]

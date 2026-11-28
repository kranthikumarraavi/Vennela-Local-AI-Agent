from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from app.core.config import Config
from app.brain.loader import ModelLoader


class LocalLLMProvider:
    """Local LLM provider backed by llama.cpp and the configured GGUF model."""

    def __init__(self) -> None:
        self.config = Config()
        self.model_loader = ModelLoader()
        self.model = None
        self._load_model()

    def _load_model(self) -> None:
        model_path = self.config.get_personality("model_path")
        if not model_path:
            return

        resolved_path = Path(model_path)
        if not resolved_path.is_absolute():
            resolved_path = (Path(__file__).resolve().parents[2] / resolved_path).resolve()

        if not resolved_path.exists():
            return

        self.model_loader.load(str(resolved_path))
        self.model = self.model_loader.get_model()

    def generate_response(self, messages: List[Dict[str, str]], *, context: List[Dict[str, str]] | None = None) -> str:
        if self.model is None:
            return "Local model is not available. Please check the configured model path."

        prompt_messages = list(messages)
        if context:
            prompt_messages = [*context, *prompt_messages]

        output = self.model.create_chat_completion(
            messages=prompt_messages,
            temperature=0.7,
            top_p=0.9,
            max_tokens=512,
        )
        return output["choices"][0]["message"]["content"].strip()

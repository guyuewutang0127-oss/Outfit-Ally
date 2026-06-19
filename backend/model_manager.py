#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Qwen3 GGUF 模型管理"""

from __future__ import annotations

import json
import os
from threading import Lock
from typing import Any, Dict, List, Optional


class QwenModelManager:
    """封装对 Qwen3 GGUF 模型的加载与推理。"""

    _instance: Optional["QwenModelManager"] = None
    _lock: Lock = Lock()

    def __init__(
        self,
        model_path: str,
        n_ctx: int = 4096,
        n_threads: Optional[int] = None,
        chat_format: str = "qwen",
    ) -> None:
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"找不到模型文件: {model_path}")

        self.model_path = model_path
        self.chat_format = chat_format
        self.n_ctx = n_ctx
        self.n_threads = n_threads

        kwargs: Dict[str, Any] = {
            "model_path": model_path,
            "n_ctx": n_ctx,
            "chat_format": chat_format,
        }
        if n_threads:
            kwargs["n_threads"] = n_threads

        try:
            from llama_cpp import Llama
        except ImportError as exc:
            raise ImportError(
                "未安装 llama-cpp-python，请运行: pip install llama-cpp-python"
            ) from exc

        self._model = Llama(**kwargs)

    @classmethod
    def get_instance(cls) -> "QwenModelManager":
        with cls._lock:
            if cls._instance is None:
                model_path = os.path.abspath(
                    os.getenv(
                        "QWEN_GGUF_PATH",
                        os.path.join(os.path.dirname(__file__), "..", "model", "Qwen3-1.7B-Q8_0.gguf"),
                    )
                )
                n_ctx = int(os.getenv("QWEN_CONTEXT_SIZE", "4096"))
                n_threads_env = os.getenv("QWEN_THREADS")
                n_threads = int(n_threads_env) if n_threads_env else None
                chat_format = os.getenv("QWEN_CHAT_FORMAT", "qwen")
                cls._instance = cls(
                    model_path=model_path,
                    n_ctx=n_ctx,
                    n_threads=n_threads,
                    chat_format=chat_format,
                )
            return cls._instance

    def chat(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 512,
        temperature: float = 0.7,
        top_p: float = 0.8,
    ) -> str:
        response = self._model.create_chat_completion(
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
            top_p=top_p,
        )

        choice = response.get("choices", [{}])[0]
        content = choice.get("message", {}).get("content", "")
        return content.strip()

    def chat_json(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 512,
        temperature: float = 0.7,
        top_p: float = 0.8,
    ) -> Dict[str, Any]:
        content = self.chat(messages, max_tokens=max_tokens, temperature=temperature, top_p=top_p)

        match = content.strip()
        if match.startswith("`"):
            match = match.strip("` ")
            if match.startswith("json"):
                match = match[4:].lstrip()

        try:
            return json.loads(match)
        except json.JSONDecodeError:
            return {"raw": content}

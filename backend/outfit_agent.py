#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Outfit Ally AI 代理，用于生成及调整穿搭建议"""

from __future__ import annotations

import json
from typing import Any, Dict, List, Optional

try:
    from .model_manager import QwenModelManager
except ImportError:  # pragma: no cover
    from model_manager import QwenModelManager  # type: ignore

_SYSTEM_PROMPT = (
    "你是一位专业的时尚顾问，擅长根据场景、气候与用户偏好推荐穿搭。"
    "请严格遵循用户提供的候选搭配信息与颜色调色板，输出结构化结果。"
)


def _format_candidate_summary(candidates: List[Dict[str, Any]]) -> str:
    lines: List[str] = []
    for candidate in candidates:
        items = ", ".join(candidate.get("items", []))
        palette = ", ".join(candidate.get("color_palette", []))
        style = ", ".join(candidate.get("style_tags", []))
        lines.append(
            f"- #{candidate.get('id', 'N/A')} {candidate.get('title', '未命名')}\n"
            f"  单品: {items}\n"
            f"  色彩: {palette or '未提供'}\n"
            f"  风格: {style or '未提供'}\n"
            f"  适配: {candidate.get('notes', '')}"
        )
    return "\n".join(lines)


def generate_outfit_plan(payload: Dict[str, Any]) -> Dict[str, Any]:
    """调用 Qwen 生成穿搭方案"""
    manager = QwenModelManager.get_instance()

    user_profile = payload.get("user_profile", {})
    weather = payload.get("weather", {})
    candidates = payload.get("candidates", [])

    if not candidates:
        raise ValueError("需要提供候选搭配数据")

    candidate_summary = _format_candidate_summary(candidates)

    system_prompt = _SYSTEM_PROMPT + (
        "输出时请使用 JSON 格式，字段包含:\n"
        "- outfits: 数组，每项包含 id、title、items、colors、style_tags、reasons、self_check、temperature_advice\n"
        "- summary: 对整体推荐做简洁说明。\n"
        "不要输出额外文字。"
    )

    weather_desc = weather.get("description") or weather.get("condition") or "未知天气"
    temperature = weather.get("temperature")

    user_prompt = (
        f"场景: {payload.get('scene', '未指定')}\n"
        f"用户信息: 性别={user_profile.get('gender', '未提供')}"
        f" 年龄段={user_profile.get('age_group', '未提供')}"
        f" 偏好={', '.join(user_profile.get('preferences', []) or ['无'])}\n"
        f"天气: 温度={temperature}°C, 描述={weather_desc}\n"
        f"活动细节: {payload.get('context', '无补充')}\n"
        "候选搭配列表:\n"
        f"{candidate_summary}\n"
        "请基于上述候选，挑选最匹配的3-4套搭配，确保多样性。"
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    result = manager.chat_json(messages, max_tokens=768)
    return result


def adjust_outfit_plan(payload: Dict[str, Any]) -> Dict[str, Any]:
    """根据用户反馈调整既有搭配"""
    manager = QwenModelManager.get_instance()

    selected_outfit = payload.get("selected_outfit")
    if not selected_outfit:
        raise ValueError("缺少选中的搭配信息")

    adjustment = payload.get("adjustment") or ""
    weather = payload.get("weather", {})
    user_profile = payload.get("user_profile", {})

    system_prompt = _SYSTEM_PROMPT + (
        "请根据用户反馈对既有搭配进行优化。"
        "输出 JSON，字段包含: \n"
        "- outfit: 调整后的搭配详情（id、title、items、colors、style_tags）\n"
        "- changes: 描述本次调整修改了哪些单品、颜色或搭配逻辑\n"
        "- suggestions: 对用户的额外建议，如配饰或注意事项\n"
        "不要输出除 JSON 之外的任何文本。"
    )

    weather_desc = weather.get("description") or weather.get("condition") or "未知天气"
    temperature = weather.get("temperature")

    original_items = ", ".join(selected_outfit.get("items", []))
    original_colors = ", ".join(selected_outfit.get("color_palette", []))

    user_prompt = (
        f"原始搭配: {selected_outfit.get('title', '未命名')}\n"
        f"单品: {original_items}\n"
        f"颜色: {original_colors or '未提供'}\n"
        f"风格标签: {', '.join(selected_outfit.get('style_tags', []))}\n"
        f"用户反馈: {adjustment or '未提供'}\n"
        f"天气: 温度={temperature}°C, 描述={weather_desc}\n"
        f"用户信息: 性别={user_profile.get('gender', '未提供')}, 偏好={', '.join(user_profile.get('preferences', []) or ['无'])}\n"
        "请在保留整体风格一致性的基础上，满足用户诉求。"
    )

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    result = manager.chat_json(messages, max_tokens=512)
    return result

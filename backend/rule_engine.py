#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""基于规则库生成穿搭候选方案"""

from __future__ import annotations

import itertools
import random
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .data.outfit_rules import SCENE_RULES


def _filter_by_temperature(items: Sequence[Dict[str, Any]], temperature: Optional[float]) -> List[Dict[str, Any]]:
    if temperature is None:
        return list(items)

    matched = [
        item for item in items if "temp" not in item or item["temp"]["min"] <= temperature <= item["temp"]["max"]
    ]
    return matched or list(items)


def _choose_palette(rule: Dict[str, Any], preferences: Optional[List[str]], rng: random.Random) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    palettes: List[Dict[str, Any]] = rule.get("color_palettes", [])
    if not palettes:
        base = {"name": "默认中性色", "colors": ["黑", "白", "灰"], "accent": "银色"}
        return base, [base]

    preferred = []
    if preferences:
        for palette in palettes:
            if any(pref.lower() in " ".join(palette.get("colors", [])).lower() for pref in preferences):
                preferred.append(palette)
    base_palette = rng.choice(preferred or palettes)

    variants = palettes.copy()
    rng.shuffle(variants)
    variants = variants[: min(4, len(variants))]
    if base_palette not in variants:
        variants = [base_palette] + variants
    return base_palette, variants


def _compose_title(top: Dict[str, Any], bottom: Dict[str, Any], palette: Dict[str, Any]) -> str:
    palette_name = palette.get("name", "精选")
    return f"{palette_name}·{top['name']}搭配{bottom['name']}"


def generate_candidates(
    scene: str,
    weather: Optional[Dict[str, Any]] = None,
    user_preferences: Optional[List[str]] = None,
    count: int = 12,
    seed: Optional[int] = None,
) -> List[Dict[str, Any]]:
    rule = SCENE_RULES.get(scene)
    if not rule:
        raise ValueError(f"未知场景: {scene}")

    temperature = None
    if weather:
        temperature = weather.get("temperature")
        if temperature is None and weather.get("forecast"):
            temperature = weather["forecast"].get("temperature")

    rng = random.Random(seed)

    comps: Dict[str, Sequence[Dict[str, Any]]] = rule["components"]  # type: ignore[index]
    tops = _filter_by_temperature(comps.get("tops", []), temperature)
    bottoms = _filter_by_temperature(comps.get("bottoms", []), temperature)
    outers = _filter_by_temperature(comps.get("outers", []), temperature)
    shoes = _filter_by_temperature(comps.get("shoes", []), temperature)
    accessories = comps.get("accessories", [])

    combinations = set()
    candidates: List[Dict[str, Any]] = []

    attempts = 0
    max_attempts = count * 10
    while len(candidates) < count and attempts < max_attempts:
        attempts += 1
        top = rng.choice(tops)
        bottom = rng.choice(bottoms)
        shoe = rng.choice(shoes)
        accessory = rng.choice(accessories)

        include_outer = False
        if temperature is None:
            include_outer = rng.random() < 0.4
        else:
            include_outer = temperature < 18 and outers and rng.random() < 0.8
        outer = rng.choice(outers) if include_outer else None

        key_items = (top["name"], bottom["name"], shoe["name"], accessory["name"], outer["name"] if outer else "-")
        if key_items in combinations:
            continue
        combinations.add(key_items)

        base_palette, variants = _choose_palette(rule, user_preferences, rng)
        items = [top["name"], bottom["name"]]
        if outer:
            items.append(outer["name"])
        items.append(shoe["name"])
        items.append(accessory["name"])

        materials: List[str] = []
        for component in (top, bottom, outer, shoe):
            if component and component.get("materials"):
                materials.extend(component["materials"])
        materials = sorted({m for m in materials})

        style_tags = set(rule["base_style_tags"])  # type: ignore[index]
        for component in (top, bottom, outer, shoe):
            if component and component.get("tags"):
                style_tags.update(component["tags"])

        note = rng.choice(rule.get("notes", ["根据场合调整层次"]))  # type: ignore[index]
        if outer:
            note += "；外层可在室内脱下保持舒适"

        candidate = {
            "id": f"{scene}_{len(candidates)+1:02d}",
            "scene": scene,
            "title": _compose_title(top, bottom, base_palette),
            "items": items,
            "style_tags": sorted(style_tags),
            "color_palette": base_palette.get("colors", []),
            "color_variants": variants,
            "materials": materials,
            "notes": note,
            "temperature_guidance": temperature,
        }
        candidates.append(candidate)

    return candidates


#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Outfit Ally 后端服务
提供实时定位与天气查询接口，为前端应用提供数据支持。
"""

import logging
import os
from datetime import datetime, timezone
from typing import Any, Dict, Optional

import requests
from flask import Flask, jsonify, request
from flask_cors import CORS

try:
    from .outfit_agent import adjust_outfit_plan, generate_outfit_plan
    from .rule_engine import generate_candidates as build_rule_candidates
except ImportError:  # pragma: no cover
    from outfit_agent import adjust_outfit_plan, generate_outfit_plan  # type: ignore
    from rule_engine import generate_candidates as build_rule_candidates  # type: ignore

# ---------------------------------------------------------------------------- #
# 配置
# ---------------------------------------------------------------------------- #
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
OPENWEATHER_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
OPENWEATHER_REVERSE_GEO_URL = "https://api.openweathermap.org/geo/1.0/reverse"

REQUEST_TIMEOUT_SECONDS = 12

logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s in %(module)s: %(message)s")
logger = logging.getLogger(__name__)

if not OPENWEATHER_API_KEY:
    logger.warning("未检测到 OPENWEATHER_API_KEY 环境变量。天气接口将返回错误。")

# ---------------------------------------------------------------------------- #
# 应用初始化
# ---------------------------------------------------------------------------- #
app = Flask(__name__)
CORS(app)


# ---------------------------------------------------------------------------- #
# 工具函数
# ---------------------------------------------------------------------------- #

def _validate_coordinates(lat: Optional[str], lon: Optional[str]) -> Optional[Dict[str, float]]:
    """校验并解析纬度和经度参数。"""
    if lat is None or lon is None:
        return None

    try:
        lat_val = float(lat)
        lon_val = float(lon)
    except (TypeError, ValueError):  # pragma: no cover - 简单类型错误
        return None

    if not (-90.0 <= lat_val <= 90.0 and -180.0 <= lon_val <= 180.0):
        return None

    return {"lat": lat_val, "lon": lon_val}


def _call_openweather(url: str, params: Dict[str, Any]) -> Dict[str, Any]:
    """调用 OpenWeather API 并处理错误。"""
    if not OPENWEATHER_API_KEY:
        raise RuntimeError("OPENWEATHER_API_KEY 未配置")

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
        data = response.json()
    except requests.HTTPError as exc:
        logger.error("OpenWeather API 返回错误: %s", exc)
        raise RuntimeError(f"OpenWeather API error: {exc}") from exc
    except requests.RequestException as exc:
        logger.error("OpenWeather API 请求失败: %s", exc)
        raise RuntimeError("无法连接到 OpenWeather 服务") from exc

    return data


# ---------------------------------------------------------------------------- #
# 路由
# ---------------------------------------------------------------------------- #
@app.route("/health", methods=["GET"])
def health_check():
    """健康检查接口。"""
    return jsonify({"status": "ok", "time": datetime.now(timezone.utc).isoformat()})


@app.route("/api/weather", methods=["GET"])
def get_weather():
    """根据经纬度获取实时天气数据。"""
    coords = _validate_coordinates(request.args.get("lat"), request.args.get("lon"))
    if not coords:
        return jsonify({"success": False, "error": "缺少或非法的经纬度参数"}), 400

    params = {
        "lat": coords["lat"],
        "lon": coords["lon"],
        "appid": OPENWEATHER_API_KEY,
        "units": "metric",
        "lang": "zh_cn",
    }

    try:
        data = _call_openweather(OPENWEATHER_WEATHER_URL, params)
    except RuntimeError as exc:
        return jsonify({"success": False, "error": str(exc)}), 502

    weather_info = {
        "success": True,
        "location": {
            "name": data.get("name"),
            "country": data.get("sys", {}).get("country"),
            "lat": data.get("coord", {}).get("lat"),
            "lon": data.get("coord", {}).get("lon"),
        },
        "weather": {
            "temperature": data.get("main", {}).get("temp"),
            "feels_like": data.get("main", {}).get("feels_like"),
            "humidity": data.get("main", {}).get("humidity"),
            "pressure": data.get("main", {}).get("pressure"),
            "description": (data.get("weather", [{}])[0] or {}).get("description"),
        },
        "wind": {
            "speed": data.get("wind", {}).get("speed"),
            "deg": data.get("wind", {}).get("deg"),
        },
        "clouds": data.get("clouds", {}).get("all"),
        "timestamp": datetime.fromtimestamp(data.get("dt", 0), tz=timezone.utc).isoformat(),
        "raw": data,
    }

    return jsonify(weather_info)


@app.route("/api/location", methods=["GET"])
def reverse_geocode():
    """根据经纬度进行反向地理编码，获取城市名称。"""
    coords = _validate_coordinates(request.args.get("lat"), request.args.get("lon"))
    if not coords:
        return jsonify({"success": False, "error": "缺少或非法的经纬度参数"}), 400

    params = {
        "lat": coords["lat"],
        "lon": coords["lon"],
        "limit": 1,
        "appid": OPENWEATHER_API_KEY,
    }

    try:
        results = _call_openweather(OPENWEATHER_REVERSE_GEO_URL, params)
    except RuntimeError as exc:
        return jsonify({"success": False, "error": str(exc)}), 502

    if not results:
        return jsonify({"success": False, "error": "未找到对应的地理信息"}), 404

    location = results[0]
    payload = {
        "success": True,
        "location": {
            "name": location.get("name"),
            "state": location.get("state"),
            "country": location.get("country"),
            "lat": location.get("lat"),
            "lon": location.get("lon"),
        },
        "raw": location,
    }

    return jsonify(payload)


@app.route("/api/outfit/generate", methods=["POST"])
def api_generate_outfit():
    """调用 Qwen 模型生成穿搭建议"""
    payload = request.get_json(silent=True) or {}

    try:
        if not payload.get("scene"):
            raise ValueError("缺少场景参数 scene")

        if not payload.get("candidates"):
            weather = payload.get("weather") or {}
            user_profile = payload.get("user_profile") or {}
            preferences = user_profile.get("preferences")
            preferred_colors = payload.get("preferred_colors")
            if preferred_colors and isinstance(preferred_colors, list):
                preferences = (preferences or []) + preferred_colors

            rule_candidates = build_rule_candidates(
                scene=payload["scene"],
                weather=weather,
                user_preferences=preferences,
                count=payload.get("candidate_count", 12),
            )
            payload["candidates"] = rule_candidates

        result = generate_outfit_plan(payload)
    except ValueError as exc:
        return jsonify({"success": False, "error": str(exc)}), 400
    except FileNotFoundError as exc:
        logger.error("模型加载失败: %s", exc)
        return jsonify({"success": False, "error": "未找到本地 Qwen 模型，请检查配置"}), 500
    except Exception as exc:  # pragma: no cover - 兜底
        logger.exception("生成穿搭建议失败")
        return jsonify({"success": False, "error": str(exc)}), 500

    return jsonify({"success": True, "data": result, "candidates": payload.get("candidates")})


@app.route("/api/outfit/adjust", methods=["POST"])
def api_adjust_outfit():
    """根据用户反馈调整穿搭方案"""
    payload = request.get_json(silent=True) or {}

    try:
        result = adjust_outfit_plan(payload)
    except ValueError as exc:
        return jsonify({"success": False, "error": str(exc)}), 400
    except FileNotFoundError as exc:
        logger.error("模型加载失败: %s", exc)
        return jsonify({"success": False, "error": "未找到本地 Qwen 模型，请检查配置"}), 500
    except Exception as exc:  # pragma: no cover - 兜底
        logger.exception("调整穿搭建议失败")
        return jsonify({"success": False, "error": str(exc)}), 500

    return jsonify({"success": True, "data": result})


if __name__ == "__main__":
    host = os.getenv("OUTFIT_ALLY_HOST", "0.0.0.0")
    port = int(os.getenv("OUTFIT_ALLY_PORT", "8000"))
    debug_enabled = os.getenv("OUTFIT_ALLY_DEBUG", "false").lower() == "true"

    logger.info("启动 Outfit Ally 后端服务 (host=%s, port=%s, debug=%s)", host, port, debug_enabled)
    app.run(host=host, port=port, debug=debug_enabled)

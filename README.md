# Outfit Ally — 网页版 AI 穿搭顾问 Demo

> Flask 后端 + 本地 Qwen（llama-cpp）+ 浏览器前端 · **Portfolio / 技术演示项目**

根据实时天气与场景偏好，结合规则引擎生成候选搭配，再调用本地 Qwen 模型输出穿搭文案。支持多轮对话调整。

**说明**：本项目仅包含网页版 MVP，作为本地 demo 使用，非生产应用。

---

## 快速开始

```powershell
cd outfit-ally

pip install -r requirements.txt

copy .env.example .env
# 编辑 .env：
#   OPENWEATHER_API_KEY=你的密钥（https://openweathermap.org）
#   QWEN_GGUF_PATH=model\Qwen3-1.7B-Q8_0.gguf

python -m backend.server
# 或双击 run.bat

# 浏览器打开 试运行/index.html
```

**验收流程**：定位 → 获取天气 → 选择场景 → 生成穿搭 → `results.html` 查看 → `chat.html` 多轮调整。

---

## 项目结构

```
outfit-ally/
├── backend/           # Flask API（天气 / 定位 / 穿搭生成与调整）
├── 试运行/            # 网页前端（index / results / chat）
├── model/config.json  # 模型配置（权重 .gguf 需本地自备，不进 Git）
├── run.bat            # 启动后端
├── requirements.txt
└── .env.example
```

| 模块 | 说明 |
|------|------|
| `backend/server.py` | REST 入口，端口 8000 |
| `backend/rule_engine.py` | 按场景 + 气温生成 ≥10 套候选 |
| `backend/outfit_agent.py` | 构建 Prompt，调用 Qwen，解析 JSON |
| `backend/model_manager.py` | llama-cpp-python 加载 GGUF |
| `试运行/index.html` | 定位、天气、场景选择 |
| `试运行/results.html` | 展示生成结果 |
| `试运行/chat.html` | 多轮 `/api/outfit/adjust` |

---

## 技术栈

- **后端**：Flask + Flask-CORS + OpenWeatherMap
- **AI**：llama-cpp-python + Qwen3 GGUF（本地推理）
- **前端**：HTML + Tailwind CSS + 原生 JS

---

## 环境要求

| 依赖 | 说明 |
|------|------|
| Python 3.10+ | |
| Qwen3 GGUF | 约 1.7GB，放 `model/` 或通过 `QWEN_GGUF_PATH` 指定 |
| OpenWeather API Key | 免费注册，用于天气与逆地理编码 |
| llama-cpp-python | `pip install` 可能较慢，Windows 需 C++ 构建工具 |

---

## API 概览

| 接口 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/api/weather` | GET | `?lat=&lon=` 实时天气 |
| `/api/location` | GET | `?lat=&lon=` 逆地理编码 |
| `/api/outfit/generate` | POST | 生成穿搭方案 |
| `/api/outfit/adjust` | POST | 根据反馈调整方案 |

---

## 数据流

```
浏览器（试运行/）
  → /api/location + /api/weather
  → rule_engine 生成候选
  → outfit_agent 调用 Qwen
  → results.html 展示
  → chat.html 多轮 adjust
```

---

## 隐私与仓库说明

- `.env` 与 `*.gguf` 已 gitignore，不会进入仓库
- 克隆后需自行配置 API Key 与模型路径

---

## License

MIT

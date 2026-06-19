# Outfit Ally 技术说明（网页版）

## 架构

- **类型**：本地运行的 AI 穿搭推荐 demo
- **模块**：Flask 后端 + 规则候选库 + Qwen3 GGUF + 静态 HTML 前端
- **数据流**：浏览器收集场景/偏好 → 后端获取天气 → 规则库生成候选 → Qwen 生成文案 → 前端展示并支持多轮调整

## 后端（`backend/`）

| 文件 | 职责 |
|------|------|
| `server.py` | Flask 入口，`/health`、`/api/weather`、`/api/location`、`/api/outfit/generate`、`/api/outfit/adjust` |
| `data/outfit_rules.py` | 按场景拆分的穿搭组件库（上衣/下装/外套/鞋/配饰 + 色板） |
| `rule_engine.py` | 结合气温与偏好动态生成 ≥10 套候选 |
| `model_manager.py` | 通过 `llama-cpp-python` 加载 `QWEN_GGUF_PATH` 指定的 GGUF |
| `outfit_agent.py` | 构建提示词 → 调用 Qwen → 解析 JSON |

## 前端（`试运行/`）

| 文件 | 职责 |
|------|------|
| `index.html` | 定位、天气、偏好选择，调用 `/api/outfit/generate`；结果写入 `localStorage` |
| `results.html` | 读取 session，展示模型输出（色板切换、收藏、再生成） |
| `chat.html` | 对选中搭配调用 `/api/outfit/adjust`，多轮对话 |
| `outfit_prompt.txt` | 提示词模板参考 |

前端默认 `API_BASE = http://localhost:8000`，与 `server.py` 端口一致。

## 环境变量（`.env`）

| 变量 | 说明 |
|------|------|
| `OPENWEATHER_API_KEY` | OpenWeatherMap 密钥 |
| `QWEN_GGUF_PATH` | 本地 GGUF 绝对或相对路径 |
| `OUTFIT_ALLY_HOST` | 默认 `0.0.0.0` |
| `OUTFIT_ALLY_PORT` | 默认 `8000` |

## 本地运行

```powershell
pip install -r requirements.txt
copy .env.example .env
python -m backend.server
# 浏览器打开 试运行/index.html
```

## 扩展方向

- 新增场景：扩展 `backend/data/outfit_rules.py` 中的 `SCENE_RULES`
- 换模型：修改 `QWEN_GGUF_PATH`
- 部署：后端可容器化；前端可改为任意静态托管（需配置 CORS 与 API 地址）

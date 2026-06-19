# 网页前端

先启动根目录后端（端口 **8000**），再打开本目录 HTML 页面。

## 页面

| 文件 | 作用 |
|------|------|
| `index.html` | 定位、天气、场景选择、生成穿搭 |
| `results.html` | 展示 AI 生成的多套方案 |
| `chat.html` | 多轮对话调整（`/api/outfit/adjust`） |

## 启动

```powershell
# 在项目根目录 outfit-ally/
pip install -r requirements.txt
copy .env.example .env
python -m backend.server
```

浏览器直接打开 `index.html`，或通过本地静态服务器访问。

## API 地址

```javascript
const API_BASE = 'http://localhost:8000';
```

详见 [backend/server.py](../backend/server.py) 与 [README_TECH.md](../README_TECH.md)。

@echo off
REM Outfit Ally 后端启动（网页版 MVP）
cd /d "%~dp0"
if exist .env (
  for /f "usebackq tokens=1,* delims==" %%a in (".env") do set "%%a=%%b"
)
echo Starting Outfit Ally backend on http://localhost:8000
python -m backend.server

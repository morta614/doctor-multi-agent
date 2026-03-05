@echo off
chcp 65001 >nul
echo ======================================================
echo   启动 Doctor Multi-Agent
echo ======================================================
echo.

echo 正在启动...
echo 工具会在浏览器中自动打开：http://localhost:8502
echo.
echo 如需停止工具，请按 Ctrl+C
echo.

streamlit run doctor_app.py --server.port 8502

pause

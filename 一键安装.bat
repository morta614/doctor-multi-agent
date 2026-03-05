@echo off
chcp 65001 >nul
echo ======================================================
echo   Doctor Multi-Agent - 一键安装脚本
echo ======================================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] 未检测到 Python，请先安装 Python 3.7 或更高版本
    echo        下载地址: https://www.python.org/downloads/
    echo.
    pause
    exit /b 1
)

echo [1/3] 检测 Python 版本...
python --version
echo.

REM 检查 pip 是否可用
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [错误] pip 不可用，请重新安装 Python
    pause
    exit /b 1
)

echo [2/3] 安装 Python 依赖包...
echo 正在安装依赖，这可能需要几分钟...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if %errorlevel% neq 0 (
    echo [错误] 依赖安装失败，请检查网络连接
    pause
    exit /b 1
)
echo 依赖安装完成！
echo.

echo [3/3] 安装完成！
echo.
echo ======================================================
echo   安装成功！现在可以运行工具了
echo ======================================================
echo.
echo 运行方法：
echo   1. 双击运行：启动工具.bat
echo   2. 或在命令行执行：streamlit run doctor_app.py
echo.
echo 工具会自动在浏览器中打开：http://localhost:8502
echo.
pause

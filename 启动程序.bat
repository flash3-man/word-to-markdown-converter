@echo off
chcp 65001 >nul
title Word转Markdown工具

echo.
echo ========================================
echo       Word转Markdown转换工具
echo ========================================
echo.

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 错误：未找到Python，请先安装Python 3.7或更高版本
    echo.
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python环境检查通过
echo.

REM 检查依赖包
echo 正在检查依赖包...
python test_converter.py
if errorlevel 1 (
    echo.
    echo ❌ 依赖检查失败，正在尝试安装依赖包...
    echo.
    python -m pip install Pillow lxml
    if errorlevel 1 (
        echo ❌ 依赖安装失败，请手动安装：
        echo    pip install Pillow lxml
        pause
        exit /b 1
    )
)

echo.
echo ✅ 环境检查完成，正在启动程序...
echo.

REM 启动主程序
python main.py

REM 如果程序异常退出，显示错误信息
if errorlevel 1 (
    echo.
    echo ❌ 程序运行出错，请检查错误信息
    pause
)

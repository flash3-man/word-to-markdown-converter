#!/usr/bin/env python3
"""
Word转Markdown转换器测试脚本
"""

import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

try:
    from main import WordToMarkdownConverter
    print("✅ 成功导入WordToMarkdownConverter")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    sys.exit(1)

def test_dependencies():
    """测试依赖包是否正确安装"""
    print("\n检查依赖包...")
    
    try:
        import tkinter
        print("✅ tkinter - OK")
    except ImportError:
        print("❌ tkinter - 未安装")
        return False
    
    try:
        from PIL import Image
        print("✅ Pillow - OK")
    except ImportError:
        print("❌ Pillow - 未安装 (pip install Pillow)")
        return False
    
    try:
        import xml.etree.ElementTree as ET
        print("✅ xml.etree.ElementTree - OK")
    except ImportError:
        print("❌ xml.etree.ElementTree - 未安装")
        return False
    
    try:
        import zipfile
        print("✅ zipfile - OK")
    except ImportError:
        print("❌ zipfile - 未安装")
        return False
    
    return True

def test_converter_creation():
    """测试转换器创建"""
    print("\n测试转换器创建...")
    try:
        converter = WordToMarkdownConverter()
        print("✅ WordToMarkdownConverter创建成功")
        return True
    except Exception as e:
        print(f"❌ WordToMarkdownConverter创建失败: {e}")
        return False

def test_gui_import():
    """测试GUI组件导入"""
    print("\n测试GUI组件...")
    try:
        import tkinter as tk
        from tkinter import ttk, filedialog, messagebox, scrolledtext
        print("✅ GUI组件导入成功")
        
        # 测试创建根窗口（不显示）
        root = tk.Tk()
        root.withdraw()  # 隐藏窗口
        root.destroy()
        print("✅ GUI窗口创建测试成功")
        return True
    except Exception as e:
        print(f"❌ GUI组件测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("Word转Markdown转换器 - 依赖检查")
    print("=" * 50)
    
    all_tests_passed = True
    
    # 测试依赖包
    if not test_dependencies():
        all_tests_passed = False
    
    # 测试转换器创建
    if not test_converter_creation():
        all_tests_passed = False
    
    # 测试GUI组件
    if not test_gui_import():
        all_tests_passed = False
    
    print("\n" + "=" * 50)
    if all_tests_passed:
        print("🎉 所有测试通过！程序应该可以正常运行。")
        print("\n运行程序:")
        print("python main.py")
    else:
        print("❌ 部分测试失败，请检查依赖安装。")
        print("\n安装依赖:")
        print("pip install -r requirements.txt")
    
    return all_tests_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

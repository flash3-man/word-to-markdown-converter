#!/usr/bin/env python3
"""
测试Word转Markdown转换功能
"""

import os
import sys
from pathlib import Path

# 添加当前目录到Python路径
sys.path.insert(0, str(Path(__file__).parent))

from main import WordToMarkdownConverter

def test_conversion():
    """测试转换功能"""
    print("Word转Markdown转换测试")
    print("=" * 50)
    
    # 查找测试文件
    test_files = []
    for ext in ['*.docx']:
        test_files.extend(Path('.').glob(f'**/{ext}'))
    
    if not test_files:
        print("❌ 未找到测试用的Word文档(.docx文件)")
        print("请在当前目录或子目录中放置一个.docx文件进行测试")
        return False
    
    print(f"找到 {len(test_files)} 个Word文档:")
    for i, file in enumerate(test_files, 1):
        print(f"  {i}. {file}")
    
    # 选择第一个文件进行测试
    test_file = test_files[0]
    print(f"\n使用文件进行测试: {test_file}")
    
    # 创建转换器
    converter = WordToMarkdownConverter()
    
    # 设置输出目录
    output_dir = Path("test_output")
    
    try:
        print("\n开始转换...")
        
        def progress_callback(message):
            print(f"  {message}")
        
        # 执行转换
        result_file = converter.convert_word_to_markdown(
            str(test_file), 
            str(output_dir), 
            progress_callback
        )
        
        print(f"\n✅ 转换成功!")
        print(f"输出文件: {result_file}")
        
        # 检查输出文件
        if os.path.exists(result_file):
            with open(result_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            print(f"\n生成的Markdown内容预览 (前500字符):")
            print("-" * 50)
            print(content[:500])
            if len(content) > 500:
                print("...")
            print("-" * 50)
            
            # 检查图片目录
            images_dir = Path(result_file).parent / "images"
            if images_dir.exists():
                image_files = list(images_dir.glob("*"))
                print(f"\n提取的图片: {len(image_files)} 个")
                for img in image_files:
                    print(f"  - {img.name}")
            else:
                print("\n未找到图片目录")
        
        return True
        
    except Exception as e:
        print(f"\n❌ 转换失败: {str(e)}")
        return False

def main():
    """主函数"""
    success = test_conversion()
    
    if success:
        print("\n🎉 转换测试完成!")
        print("\n你可以:")
        print("1. 查看 test_output 目录中的转换结果")
        print("2. 运行 'python main.py' 启动GUI界面")
    else:
        print("\n❌ 转换测试失败")
        print("请检查错误信息并确保有可用的.docx文件")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

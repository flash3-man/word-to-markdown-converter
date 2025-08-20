#!/usr/bin/env python3
"""
需求文档智能拆分工具
根据业务模块对需求文档进行拆分，生成独立的模块化文档
"""

import os
import re
from pathlib import Path
from datetime import datetime
import zipfile

class DocumentSplitter:
    def __init__(self):
        self.modules = {
            "系统架构": {
                "keywords": ["技术架构", "微服务", "后端", "数据库", "技术栈"],
                "sections": ["技术架构需求", "微服务组件", "后台管理", "后台登录", "日志管理", "任务调度"]
            },
            "移动端综合": {
                "keywords": ["移动端", "APP", "H5", "首页", "综合"],
                "sections": ["移动端", "综合", "首页", "顶部内容汇总", "首页表头汇总", "快速功能入口"]
            },
            "员工管理": {
                "keywords": ["员工", "月报", "业绩", "销售数据"],
                "sections": ["员工月报", "员工月报表的业绩信息模块", "筛选栏", "数据区展示模块"]
            },
            "目标管理": {
                "keywords": ["目标", "进度", "完成率", "指标"],
                "sections": ["目标管理", "目标列表", "目标维度切换", "条件筛选", "目标看板"]
            },
            "大屏展示": {
                "keywords": ["大屏", "投屏", "电视", "会议"],
                "sections": ["电视大屏", "投屏", "会议投屏"]
            },
            "数据指标": {
                "keywords": ["指标", "计算", "销售金额", "退货金额", "净销售额"],
                "sections": ["指标计算说明", "参考指标"]
            }
        }
        
    def read_document(self, file_path):
        """读取文档内容"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"读取文档失败: {e}")
            return None
    
    def extract_sections(self, content):
        """提取文档中的各个章节"""
        sections = {}
        current_section = "前言"
        current_content = []

        lines = content.split('\n')
        in_table = False
        table_content = []

        for i, line in enumerate(lines):
            # 检测表格开始
            if line.startswith('### 📊 表格'):
                if current_content:
                    sections[current_section] = '\n'.join(current_content)
                current_section = f"表格_{line.split('表格')[1].strip()}"
                current_content = [line]
                in_table = True
                continue

            # 检测功能模块标题
            if line.startswith('- ') and len(line.strip()) < 20 and not line.strip().endswith('.'):
                if current_content:
                    sections[current_section] = '\n'.join(current_content)
                current_section = line.strip('- ').strip()
                current_content = [line]
                in_table = False
                continue

            # 检测主标题
            if line.startswith('#') and not line.startswith('###'):
                if current_content:
                    sections[current_section] = '\n'.join(current_content)
                current_section = line.strip('#').strip()
                current_content = [line]
                in_table = False
                continue

            # 检测参考指标部分
            if line.strip() == "参考指标":
                if current_content:
                    sections[current_section] = '\n'.join(current_content)
                current_section = "参考指标"
                current_content = [line]
                # 收集所有剩余内容到参考指标
                current_content.extend(lines[i+1:])
                break

            current_content.append(line)

        # 保存最后一个章节
        if current_content:
            sections[current_section] = '\n'.join(current_content)

        return sections
    
    def classify_sections(self, sections):
        """将章节分类到不同模块"""
        module_contents = {module: [] for module in self.modules.keys()}
        unclassified = []
        
        for section_name, section_content in sections.items():
            classified = False
            
            # 检查每个模块的关键词
            for module_name, module_info in self.modules.items():
                keywords = module_info["keywords"]
                section_keywords = module_info["sections"]
                
                # 检查章节名是否匹配关键词
                section_lower = section_name.lower()
                content_lower = section_content.lower()
                
                if any(keyword.lower() in section_lower for keyword in keywords) or \
                   any(keyword.lower() in content_lower for keyword in keywords) or \
                   any(section_name in section_keywords for section_keywords in [section_keywords]):
                    module_contents[module_name].append({
                        'section_name': section_name,
                        'content': section_content
                    })
                    classified = True
                    break
            
            if not classified:
                unclassified.append({
                    'section_name': section_name,
                    'content': section_content
                })
        
        return module_contents, unclassified
    
    def generate_module_document(self, module_name, sections, original_images_path):
        """生成单个模块的文档"""
        timestamp = datetime.now().strftime("%Y-%m-%d")
        
        # 文档头部
        doc_content = f"""# {module_name}_需求分析

**文档版本**: 1.0  
**生成日期**: {timestamp}  
**文档状态**: 基于需求文档拆分生成  

> 📄 **文档说明**: 本文档从原始需求文档中拆分生成，专注于{module_name}相关功能
> 
> 🎨 **查看样式版本**: 建议使用Markdown编辑器查看获得更好的阅读体验
> 
> 🔗 **指标链接**: 文档中的 `[数字]` 为指标引用，具体说明请参考数据指标模块文档
> 
> 🖼️ **图片说明**: 所有图片文件位于 `images/` 文件夹中

---

## 模块概述

本文档涵盖{module_name}相关的功能需求、业务流程和技术实现要求。

## 功能详述

"""
        
        # 添加各个章节内容
        for section in sections:
            section_name = section['section_name']
            section_content = section['content']
            
            # 跳过已经是标题的内容
            if not section_content.startswith('#'):
                doc_content += f"\n### {section_name}\n\n"
            
            doc_content += section_content + "\n\n"
        
        # 添加相关说明
        doc_content += f"""
---

## 相关文档

- 完整需求文档: `需求文档.md`
- 系统架构文档: `系统架构_需求分析.md`
- 其他模块文档: 请查看同目录下的其他模块文档

## 注意事项

1. 本文档为模块化拆分文档，完整业务流程请参考原始需求文档
2. 图片引用路径相对于文档根目录
3. 指标计算详情请参考数据指标模块文档
4. 如需修改需求，请更新原始文档并重新拆分

**文档生成时间**: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""
        
        return doc_content
    
    def split_document(self, input_file, output_dir="split_modules"):
        """拆分文档主函数"""
        print(f"🚀 开始拆分文档: {input_file}")
        
        # 读取原始文档
        content = self.read_document(input_file)
        if not content:
            return False
        
        # 创建输出目录
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        # 复制images目录
        images_src = Path("word/images")
        images_dst = output_path / "images"
        if images_src.exists():
            import shutil
            if images_dst.exists():
                shutil.rmtree(images_dst)
            shutil.copytree(images_src, images_dst)
            print(f"📁 已复制图片目录到: {images_dst}")
        
        # 提取章节
        print("📖 正在分析文档结构...")
        sections = self.extract_sections(content)
        print(f"📋 发现 {len(sections)} 个章节")
        
        # 分类章节
        print("🔍 正在分类章节...")
        module_contents, unclassified = self.classify_sections(sections)
        
        # 生成模块文档
        generated_files = []
        for module_name, sections in module_contents.items():
            if sections:  # 只生成有内容的模块
                print(f"📝 正在生成 {module_name} 模块文档...")
                doc_content = self.generate_module_document(module_name, sections, images_dst)
                
                # 保存文档
                filename = f"{module_name}_需求分析.md"
                file_path = output_path / filename
                
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(doc_content)
                
                generated_files.append(str(file_path))
                print(f"✅ 已生成: {filename}")
        
        # 处理未分类内容
        if unclassified:
            print("📝 正在生成其他内容文档...")
            other_content = self.generate_module_document("其他功能", unclassified, images_dst)
            other_file = output_path / "其他功能_需求分析.md"
            
            with open(other_file, 'w', encoding='utf-8') as f:
                f.write(other_content)
            
            generated_files.append(str(other_file))
            print(f"✅ 已生成: 其他功能_需求分析.md")
        
        # 生成索引文档
        self.generate_index_document(output_path, generated_files)
        
        # 创建压缩包
        zip_file = self.create_package(output_path)
        
        print(f"\n🎉 文档拆分完成!")
        print(f"📁 输出目录: {output_path}")
        print(f"📦 压缩包: {zip_file}")
        print(f"📄 生成文件数: {len(generated_files)}")
        
        return True
    
    def generate_index_document(self, output_path, generated_files):
        """生成索引文档"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        index_content = f"""# 需求文档模块化拆分索引

**生成时间**: {timestamp}  
**拆分工具**: 需求文档智能拆分工具  

## 📋 模块列表

本次拆分共生成以下模块文档：

"""
        
        for i, file_path in enumerate(generated_files, 1):
            filename = Path(file_path).name
            module_name = filename.replace('_需求分析.md', '')
            index_content += f"{i}. **{module_name}模块** - [`{filename}`](./{filename})\n"
        
        index_content += f"""

## 📁 文件结构

```
split_modules/
├── README.md                    # 本索引文档
├── images/                      # 图片资源目录
"""
        
        for file_path in generated_files:
            filename = Path(file_path).name
            index_content += f"├── {filename:<30} # 模块文档\n"
        
        index_content += f"""└── 需求文档模块化拆分_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip  # 完整压缩包
```

## 🎯 使用说明

1. **查看模块文档**: 点击上方链接或直接打开对应的 `.md` 文件
2. **图片查看**: 所有图片都在 `images/` 目录中，文档中的图片引用已正确设置路径
3. **指标说明**: 文档中的 `[数字]` 格式为指标引用，具体说明请查看数据指标模块文档
4. **完整需求**: 如需查看完整需求，请参考原始 `需求文档.md` 文件

## 📊 拆分统计

- **原始文档**: 需求文档.md (约900行)
- **拆分模块**: {len(generated_files)} 个
- **图片文件**: {len(list(Path(output_path / 'images').glob('*.*')) if (output_path / 'images').exists() else [])} 个
- **拆分方式**: 基于业务模块和功能关键词智能分类

## 🔄 更新说明

如需更新模块文档：
1. 修改原始需求文档
2. 重新运行拆分工具
3. 替换对应的模块文档

---

**工具版本**: 1.0  
**技术支持**: 需求文档智能拆分工具
"""
        
        # 保存索引文档
        index_file = output_path / "README.md"
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(index_content)
        
        print(f"📋 已生成索引文档: README.md")
    
    def create_package(self, output_path):
        """创建压缩包"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        zip_filename = f"需求文档模块化拆分_{timestamp}.zip"
        zip_path = output_path / zip_filename
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for file_path in output_path.rglob('*'):
                if file_path.is_file() and not file_path.name.endswith('.zip'):
                    arcname = file_path.relative_to(output_path)
                    zipf.write(file_path, arcname)
        
        return zip_path

def main():
    """主函数"""
    print("🎯 需求文档智能拆分工具")
    print("=" * 50)
    
    splitter = DocumentSplitter()
    
    # 拆分需求文档
    input_file = "word/需求文档.md"
    if not Path(input_file).exists():
        print(f"❌ 找不到输入文件: {input_file}")
        return
    
    success = splitter.split_document(input_file)
    
    if success:
        print("\n✅ 拆分任务完成!")
        print("📖 请查看 split_modules/ 目录中的文档")
        print("📋 建议先阅读 README.md 了解文档结构")
    else:
        print("\n❌ 拆分任务失败!")

if __name__ == "__main__":
    main()

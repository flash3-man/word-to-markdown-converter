import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET
from PIL import Image
import base64
import re
from datetime import datetime
import shutil

class WordToMarkdownConverter:
    def __init__(self):
        self.namespaces = {
            'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
            'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
            'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
            'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
            'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture'
        }
        self.relationships = {}
        self.image_counter = 0

    def convert_word_to_markdown(self, word_file_path, output_dir, progress_callback=None):
        """
        将Word文档转换为Markdown格式
        """
        try:
            word_path = Path(word_file_path)
            output_path = Path(output_dir)

            # 创建输出目录
            output_path.mkdir(parents=True, exist_ok=True)

            # 创建图片目录
            images_dir = output_path / "images"
            images_dir.mkdir(exist_ok=True)

            if progress_callback:
                progress_callback("正在解析Word文档...")

            # 重置计数器
            self.image_counter = 0
            self.relationships = {}

            # 解压Word文档
            with zipfile.ZipFile(word_file_path, 'r') as zip_ref:
                # 读取关系文件
                self._load_relationships(zip_ref, progress_callback)

                # 读取主文档
                document_xml = zip_ref.read('word/document.xml')

                # 提取图片
                self._extract_images(zip_ref, images_dir, progress_callback)

                # 解析XML并转换为Markdown
                root = ET.fromstring(document_xml)

                if progress_callback:
                    progress_callback("正在转换为Markdown格式...")

                markdown_content = self._convert_xml_to_markdown(root, images_dir)

                # 保存Markdown文件
                md_file_path = output_path / f"{word_path.stem}.md"
                enhanced_markdown = self._enhance_markdown_format(markdown_content, word_path.stem)
                with open(md_file_path, 'w', encoding='utf-8') as f:
                    f.write(enhanced_markdown)

                # 生成带样式的HTML文件
                if progress_callback:
                    progress_callback("正在生成HTML文件...")

                html_file_path = output_path / f"{word_path.stem}.html"
                html_content = self._convert_markdown_to_html(markdown_content, word_path.stem)
                with open(html_file_path, 'w', encoding='utf-8') as f:
                    f.write(html_content)

                if progress_callback:
                    progress_callback("转换完成！")

                return str(md_file_path)

        except Exception as e:
            raise Exception(f"转换失败: {str(e)}")

    def _load_relationships(self, zip_ref, progress_callback=None):
        """
        加载关系文件，用于图片引用
        """
        try:
            if progress_callback:
                progress_callback("正在加载文档关系...")

            # 读取主文档关系文件
            rels_xml = zip_ref.read('word/_rels/document.xml.rels')
            rels_root = ET.fromstring(rels_xml)

            # 解析关系
            for rel in rels_root.findall('.//{http://schemas.openxmlformats.org/package/2006/relationships}Relationship'):
                rel_id = rel.get('Id')
                target = rel.get('Target')
                rel_type = rel.get('Type')

                if rel_type and 'image' in rel_type.lower():
                    # 移除media/前缀，只保留文件名
                    if target.startswith('media/'):
                        filename = target[6:]  # 移除'media/'
                    else:
                        filename = target
                    self.relationships[rel_id] = filename

            if progress_callback:
                progress_callback(f"加载了 {len(self.relationships)} 个图片关系")

        except Exception as e:
            if progress_callback:
                progress_callback(f"关系文件加载警告: {str(e)}")

    def _extract_images(self, zip_ref, images_dir, progress_callback=None):
        """
        从Word文档中提取图片
        """
        try:
            # 获取所有图片文件
            image_files = [f for f in zip_ref.namelist() if f.startswith('word/media/') and not f.endswith('/')]

            # 创建原始文件名到新文件名的映射
            filename_mapping = {}

            for i, image_file in enumerate(image_files):
                if progress_callback:
                    progress_callback(f"正在提取图片 {i+1}/{len(image_files)}...")

                # 读取图片数据
                image_data = zip_ref.read(image_file)

                # 获取原始文件名和扩展名
                original_filename = Path(image_file).name
                file_extension = Path(image_file).suffix

                # 生成新的文件名
                self.image_counter += 1
                new_filename = f"image_{self.image_counter:03d}{file_extension}"

                # 保存图片
                output_path = images_dir / new_filename
                with open(output_path, 'wb') as f:
                    f.write(image_data)

                # 记录文件名映射
                filename_mapping[original_filename] = new_filename

            # 更新关系映射
            for rel_id, original_filename in self.relationships.items():
                if original_filename in filename_mapping:
                    self.relationships[rel_id] = filename_mapping[original_filename]

            if progress_callback:
                progress_callback(f"图片提取完成，更新了 {len(filename_mapping)} 个文件映射")

        except Exception as e:
            if progress_callback:
                progress_callback(f"图片提取警告: {str(e)}")

    def _convert_xml_to_markdown(self, root, images_dir):
        """
        将XML转换为Markdown格式
        """
        markdown_lines = []

        # 遍历文档体中的所有元素
        body = root.find('.//w:body', self.namespaces)
        if body is None:
            return "# 无法解析文档内容"

        for element in body:
            if element.tag.endswith('}p'):  # 段落
                md_line = self._convert_paragraph_to_markdown(element, images_dir)
                if md_line and md_line.strip():
                    markdown_lines.append(md_line)

            elif element.tag.endswith('}tbl'):  # 表格
                table_md = self._convert_table_to_markdown(element)
                if table_md:
                    markdown_lines.extend([''] + table_md + [''])

            elif element.tag.endswith('}sectPr'):  # 节属性，跳过
                continue

        # 处理参考指标部分，为每个指标添加锚点ID
        markdown_lines = self._process_reference_indicators(markdown_lines)

        # 清理空行
        cleaned_lines = []
        prev_empty = False
        for line in markdown_lines:
            if line.strip():
                cleaned_lines.append(line)
                prev_empty = False
            elif not prev_empty:
                cleaned_lines.append('')
                prev_empty = True

        return '\n'.join(cleaned_lines)

    def _generate_indicator_references(self, markdown_lines):
        """
        不再自动生成指标参考部分，因为文档中已有"参考指标"部分
        """
        # 返回空列表，不生成自动指标参考
        return []

    def _process_reference_indicators(self, markdown_lines):
        """
        处理参考指标部分，为每个指标添加锚点ID
        """
        import re
        processed_lines = []
        in_reference_section = False
        indicator_counter = 0

        for line in markdown_lines:
            # 检测是否进入参考指标部分
            if line.strip() == "参考指标":
                in_reference_section = True
                processed_lines.append(line)
                continue

            # 如果在参考指标部分
            if in_reference_section:
                # 检测指标项（以 "- " 开头的行）
                if line.startswith('- '):
                    indicator_counter += 1
                    # 提取指标名称
                    indicator_name = line[2:].strip()
                    # 添加锚点ID
                    processed_lines.append(f'<a id="indicator-{indicator_counter}"></a>')
                    processed_lines.append(f'- **[{indicator_counter}]** {indicator_name}')
                else:
                    processed_lines.append(line)

                # 检测是否离开参考指标部分（遇到新的标题或结束）
                if line.startswith('#') and line.strip() != "参考指标":
                    in_reference_section = False
            else:
                processed_lines.append(line)

        return processed_lines

    def _convert_markdown_to_html(self, markdown_content, title):
        """
        将Markdown内容转换为带样式的HTML
        """
        import re

        # HTML模板
        html_template = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'Helvetica Neue', Helvetica, Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #fff;
        }}

        h1, h2, h3, h4, h5, h6 {{
            color: #2c3e50;
            margin-top: 2em;
            margin-bottom: 1em;
            font-weight: 600;
        }}

        h1 {{
            font-size: 2.5em;
            border-bottom: 3px solid #3498db;
            padding-bottom: 0.3em;
        }}

        h2 {{
            font-size: 2em;
            border-bottom: 2px solid #e74c3c;
            padding-bottom: 0.3em;
        }}

        h3 {{
            font-size: 1.5em;
            color: #e67e22;
        }}

        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 1.5em 0;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            border-radius: 8px;
            overflow: hidden;
        }}

        th, td {{
            border: 1px solid #ddd;
            padding: 12px 15px;
            text-align: left;
            vertical-align: top;
        }}

        th {{
            background-color: #3498db;
            color: white;
            font-weight: 600;
            text-align: center;
        }}

        tr:nth-child(even) {{
            background-color: #f8f9fa;
        }}

        tr:hover {{
            background-color: #e8f4fd;
        }}

        img {{
            max-width: 100%;
            height: auto;
            border-radius: 4px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin: 5px 0;
        }}

        ul, ol {{
            margin: 1em 0;
            padding-left: 2em;
        }}

        li {{
            margin: 0.5em 0;
        }}

        a {{
            color: #3498db;
            text-decoration: none;
            border-bottom: 1px dotted #3498db;
        }}

        a:hover {{
            color: #2980b9;
            border-bottom: 1px solid #2980b9;
        }}

        code {{
            background-color: #f4f4f4;
            padding: 2px 4px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}

        blockquote {{
            border-left: 4px solid #3498db;
            margin: 1em 0;
            padding: 0.5em 1em;
            background-color: #f8f9fa;
            font-style: italic;
        }}

        .indicator-ref {{
            background-color: #e8f5e8;
            padding: 1em;
            border-radius: 8px;
            margin: 2em 0;
        }}

        .indicator-ref h2 {{
            color: #27ae60;
            border-bottom: 2px solid #27ae60;
        }}

        .indicator-item {{
            margin: 0.5em 0;
            padding: 0.5em;
            background-color: white;
            border-radius: 4px;
            border-left: 3px solid #27ae60;
        }}

        .table-container {{
            overflow-x: auto;
            margin: 1.5em 0;
        }}

        @media (max-width: 768px) {{
            body {{
                padding: 10px;
            }}

            table {{
                font-size: 0.9em;
            }}

            th, td {{
                padding: 8px 10px;
            }}
        }}
    </style>
</head>
<body>
{content}
</body>
</html>"""

        # 转换Markdown到HTML
        html_content = self._markdown_to_html_content(markdown_content)

        return html_template.format(title=title, content=html_content)

    def _markdown_to_html_content(self, markdown_content):
        """
        将Markdown内容转换为HTML内容
        """
        import re

        lines = markdown_content.split('\n')
        html_lines = []
        in_table = False
        in_indicator_section = False

        for line in lines:
            line = line.strip()

            if not line:
                if not in_table:
                    html_lines.append('<br>')
                continue

            # 处理标题
            if line.startswith('#'):
                level = len(line) - len(line.lstrip('#'))
                title_text = line.lstrip('# ').strip()

                # 检查是否是指标参考部分
                if '指标参考' in title_text:
                    in_indicator_section = True
                    html_lines.append(f'<div class="indicator-ref">')
                    html_lines.append(f'<h{level}>{title_text}</h{level}>')
                else:
                    html_lines.append(f'<h{level}>{title_text}</h{level}>')
                continue

            # 处理表格
            if line.startswith('|'):
                if not in_table:
                    html_lines.append('<div class="table-container">')
                    html_lines.append('<table>')
                    in_table = True

                # 处理表格行
                cells = [cell.strip() for cell in line.split('|')[1:-1]]

                # 检查是否是分隔行
                if all(cell.strip() in ['---', ''] or cell.strip().startswith('---') for cell in cells):
                    continue

                # 判断是否是表头（第一行）
                is_header = not any('<' in cell or '![' in cell for cell in cells)
                tag = 'th' if is_header and '![' not in line else 'td'

                html_line = '<tr>'
                for cell in cells:
                    # 处理图片
                    cell = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" title="\1">', cell)
                    # 处理链接
                    cell = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', cell)
                    # 处理粗体
                    cell = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', cell)
                    # 处理斜体
                    cell = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', cell)

                    html_line += f'<{tag}>{cell}</{tag}>'
                html_line += '</tr>'
                html_lines.append(html_line)
                continue
            else:
                if in_table:
                    html_lines.append('</table>')
                    html_lines.append('</div>')
                    in_table = False

            # 处理列表
            if line.startswith('- '):
                list_item = line[2:].strip()
                # 处理图片
                list_item = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" title="\1">', list_item)
                # 处理链接
                list_item = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', list_item)
                # 处理粗体
                list_item = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', list_item)
                html_lines.append(f'<ul><li>{list_item}</li></ul>')
                continue

            # 处理指标参考项
            if in_indicator_section and line.startswith('<a id='):
                html_lines.append(f'<div class="indicator-item">')
                html_lines.append(line)
                continue
            elif in_indicator_section and line.startswith('**[') and line.endswith('**'):
                html_lines.append(line.replace('**', '<strong>').replace('**', '</strong>'))
                html_lines.append('</div>')
                continue

            # 处理普通段落
            paragraph = line
            # 处理图片
            paragraph = re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', r'<img src="\2" alt="\1" title="\1">', paragraph)
            # 处理链接
            paragraph = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', paragraph)
            # 处理粗体
            paragraph = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', paragraph)
            # 处理斜体
            paragraph = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', paragraph)

            html_lines.append(f'<p>{paragraph}</p>')

        # 关闭未关闭的标签
        if in_table:
            html_lines.append('</table>')
            html_lines.append('</div>')

        if in_indicator_section:
            html_lines.append('</div>')

        return '\n'.join(html_lines)

    def _enhance_markdown_format(self, markdown_content, title):
        """
        增强Markdown格式，添加样式提示和元数据
        """
        enhanced_lines = []

        # 添加文档头部信息
        enhanced_lines.extend([
            f"# {title}",
            "",
            "> 📄 **文档说明**: 本文档由Word自动转换生成",
            "> ",
            f"> 🎨 **查看样式版本**: 请打开同目录下的 `{title}.html` 文件获得更好的阅读体验",
            "> ",
            "> 🔗 **指标链接**: 文档中的 `[数字]` 为可点击的指标引用，点击可跳转到文档末尾的指标说明",
            "> ",
            "> 🖼️ **图片说明**: 所有图片已提取到 `images/` 文件夹中",
            "",
            "---",
            ""
        ])

        # 处理原始内容
        lines = markdown_content.split('\n')
        in_table = False
        table_count = 0

        for i, line in enumerate(lines):
            # 跳过原始标题（如果存在）
            if i == 0 and line.startswith('#'):
                continue

            # 检测表格开始
            if line.startswith('|') and not in_table:
                in_table = True
                table_count += 1
                enhanced_lines.extend([
                    "",
                    f"### 📊 表格 {table_count}",
                    ""
                ])

            # 检测表格结束
            if in_table and not line.startswith('|') and line.strip():
                in_table = False
                enhanced_lines.append("")

            # 处理指标参考部分
            if line.strip() == "## 指标参考":
                enhanced_lines.extend([
                    "",
                    "---",
                    "",
                    "## 📋 指标参考",
                    "",
                    "> 💡 **使用说明**: 以下是文档中所有指标的详细说明。点击文档中的指标链接可以快速跳转到对应说明。",
                    ""
                ])
                continue

            # 处理指标项
            if line.startswith('<a id="indicator-'):
                enhanced_lines.append("")
                enhanced_lines.append(line)
                continue
            elif line.startswith('**[') and line.endswith('**'):
                enhanced_lines.append(f"🔖 {line}")
                continue

            enhanced_lines.append(line)

        # 添加文档尾部
        enhanced_lines.extend([
            "",
            "---",
            "",
            "## 📝 转换信息",
            "",
            f"- **转换时间**: {self._get_current_time()}",
            f"- **原始文件**: Word文档",
            f"- **转换工具**: Word转Markdown转换器",
            f"- **图片数量**: {len([l for l in lines if '![' in l])} 个",
            f"- **表格数量**: {table_count} 个",
            "",
            "> 💡 **提示**: 如需更好的阅读体验，请使用支持Markdown的编辑器（如Typora、Mark Text等）或查看HTML版本。"
        ])

        return '\n'.join(enhanced_lines)

    def _get_current_time(self):
        """获取当前时间字符串"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def _convert_paragraph_to_markdown(self, para, images_dir):
        """
        将段落转换为Markdown格式
        """
        # 检查段落属性
        para_props = para.find('.//w:pPr', self.namespaces)

        # 检查是否是标题（通过多种方式）
        if para_props is not None:
            # 方式1：通过样式名称
            style = para_props.find('.//w:pStyle', self.namespaces)
            if style is not None:
                style_val = style.get(f'{{{self.namespaces["w"]}}}val', '')
                if 'Heading' in style_val or 'heading' in style_val or style_val.startswith('Heading') or style_val.startswith('标题'):
                    level = self._extract_heading_level(style_val)
                    text = self._extract_text_from_paragraph_with_formatting(para, images_dir)
                    if text.strip():
                        return f"{'#' * level} {text.strip()}"

            # 方式2：通过字体大小判断标题
            text_content = self._extract_text_from_paragraph(para)
            if text_content.strip():
                heading_level = self._detect_heading_by_font_size(para)
                if heading_level > 0:
                    formatted_text = self._extract_text_from_paragraph_with_formatting(para, images_dir)
                    return f"{'#' * heading_level} {formatted_text.strip()}"

            # 检查是否是列表项
            num_pr = para_props.find('.//w:numPr', self.namespaces)
            if num_pr is not None:
                text = self._extract_text_from_paragraph_with_formatting(para, images_dir)
                if text.strip():
                    # 简单处理为无序列表
                    return f"- {text.strip()}"

        # 处理普通段落（包含文本、格式和图片）
        result = self._extract_text_from_paragraph_with_formatting(para, images_dir)

        # 处理指标引用 [数字] 格式，添加锚点链接
        result = self._add_indicator_links(result)

        return result.strip() if result else ''

    def _detect_heading_by_font_size(self, para):
        """
        通过字体大小检测标题级别
        """
        for run in para.findall('.//w:r', self.namespaces):
            run_props = run.find('.//w:rPr', self.namespaces)
            if run_props is not None:
                # 检查字体大小
                sz = run_props.find('.//w:sz', self.namespaces)
                if sz is not None:
                    size_val = sz.get(f'{{{self.namespaces["w"]}}}val')
                    if size_val:
                        try:
                            font_size = int(size_val)
                            # 根据字体大小判断标题级别（Word中字体大小单位是半磅）
                            if font_size >= 32:  # 16磅以上
                                return 1
                            elif font_size >= 28:  # 14磅
                                return 2
                            elif font_size >= 26:  # 13磅
                                return 3
                            elif font_size >= 24:  # 12磅
                                return 4
                        except ValueError:
                            pass

                # 检查是否加粗且字体较大
                bold = run_props.find('.//w:b', self.namespaces)
                if bold is not None:
                    text = self._extract_text_from_run(run)
                    if text and len(text.strip()) < 50:  # 短文本且加粗可能是标题
                        return 3

        return 0

    def _extract_text_from_paragraph_with_formatting(self, para, images_dir):
        """
        从段落中提取文本，保留格式和图片
        """
        parts = []

        # 处理段落中的所有元素，按顺序处理
        for element in para:
            if element.tag.endswith('}r'):  # 文本运行
                # 处理文本运行中的文本
                text = self._extract_text_from_run(element)
                if text:
                    formatted_text = self._apply_formatting(element, text)
                    parts.append(formatted_text)

                # 处理文本运行中的图片
                run_drawings = element.findall('.//w:drawing', self.namespaces)
                for drawing in run_drawings:
                    image_md = self._convert_image_to_markdown(drawing, images_dir)
                    if image_md:
                        parts.append(image_md)

                # 处理文本运行中的旧版图片
                run_picts = element.findall('.//w:pict', self.namespaces)
                for pict in run_picts:
                    image_md = self._convert_legacy_image(pict, images_dir)
                    if image_md:
                        parts.append(image_md)

            elif element.tag.endswith('}drawing'):  # 直接的图片元素
                image_md = self._convert_image_to_markdown(element, images_dir)
                if image_md:
                    parts.append(image_md)

            elif element.tag.endswith('}pict'):  # 直接的旧版图片格式
                image_md = self._convert_legacy_image(element, images_dir)
                if image_md:
                    parts.append(image_md)

        # 连接所有部分
        if not parts:
            return ''

        # 用空格连接，但图片前后添加换行
        result = ''
        for i, part in enumerate(parts):
            if i == 0:
                result = part
            else:
                # 如果当前或前一个是图片，添加换行
                if part.startswith('![') or parts[i-1].startswith('!['):
                    result += '\n' + part
                else:
                    result += ' ' + part

        # 修复图片引用格式问题
        import re
        # 修复类似 ![16](#indicator-16)(images/image_014.jpeg) 的错误格式
        result = re.sub(r'\[(\d+)\]\(#indicator-\1\)\(images/([^)]+)\)', r'![\1](images/\2)', result)
        # 修复双感叹号问题
        result = re.sub(r'!!\[', r'![', result)

        return result

    def _add_indicator_links(self, text):
        """
        为指标引用添加锚点链接
        """
        import re
        # 匹配 [数字] 格式
        pattern = r'\[(\d+)\]'

        def replace_indicator(match):
            number = match.group(1)
            return f'[{number}](#indicator-{number})'

        return re.sub(pattern, replace_indicator, text)

    def _convert_legacy_image(self, pict_element, images_dir):
        """
        转换旧版图片格式
        """
        try:
            # 查找图片数据
            for elem in pict_element.iter():
                if 'imagedata' in elem.tag.lower():
                    rel_id = elem.get(f'{{{self.namespaces["r"]}}}id')
                    if rel_id and rel_id in self.relationships:
                        image_filename = self.relationships[rel_id]
                        return f"![image](images/{image_filename})"
            return ""
        except Exception:
            return ""

    def _extract_heading_level(self, style_val):
        """
        提取标题级别
        """
        import re
        match = re.search(r'(\d+)', style_val)
        if match:
            return min(int(match.group(1)), 6)  # Markdown最多支持6级标题
        return 1

    def _extract_text_from_paragraph(self, para):
        """
        从段落中提取纯文本
        """
        texts = []
        for t in para.findall('.//w:t', self.namespaces):
            if t.text:
                texts.append(t.text)
        return ''.join(texts)

    def _extract_text_from_run(self, run):
        """
        从run中提取文本
        """
        texts = []
        for t in run.findall('.//w:t', self.namespaces):
            if t.text:
                texts.append(t.text)
        return ''.join(texts)

    def _apply_formatting(self, run, text):
        """
        应用文本格式
        """
        if not text.strip():
            return text

        # 获取运行属性
        run_props = run.find('.//w:rPr', self.namespaces)
        if run_props is None:
            return text

        formatted_text = text

        # 检查粗体
        bold = run_props.find('.//w:b', self.namespaces)
        if bold is not None:
            # 检查是否明确设置为false
            val = bold.get(f'{{{self.namespaces["w"]}}}val')
            if val != '0' and val != 'false':
                formatted_text = f"**{formatted_text}**"

        # 检查斜体
        italic = run_props.find('.//w:i', self.namespaces)
        if italic is not None:
            val = italic.get(f'{{{self.namespaces["w"]}}}val')
            if val != '0' and val != 'false':
                formatted_text = f"*{formatted_text}*"

        # 检查下划线
        underline = run_props.find('.//w:u', self.namespaces)
        if underline is not None:
            val = underline.get(f'{{{self.namespaces["w"]}}}val')
            if val and val not in ['none', '0', 'false']:
                formatted_text = f"<u>{formatted_text}</u>"

        # 检查删除线
        strike = run_props.find('.//w:strike', self.namespaces)
        if strike is not None:
            val = strike.get(f'{{{self.namespaces["w"]}}}val')
            if val != '0' and val != 'false':
                formatted_text = f"~~{formatted_text}~~"

        return formatted_text

    def _convert_image_to_markdown(self, drawing, images_dir):
        """
        将图片转换为Markdown格式
        """
        try:
            # 查找图片引用
            blip = drawing.find('.//a:blip', self.namespaces)
            if blip is not None:
                embed_id = blip.get(f'{{{self.namespaces["r"]}}}embed')
                if embed_id:
                    if embed_id in self.relationships:
                        # 获取图片文件名
                        image_filename = self.relationships[embed_id]

                        # 尝试获取图片描述
                        desc_elem = drawing.find('.//wp:docPr', self.namespaces)
                        alt_text = "image"
                        if desc_elem is not None:
                            alt_text = desc_elem.get('descr', 'image') or desc_elem.get('title', 'image')
                            # 清理alt_text，避免包含特殊字符
                            if alt_text:
                                alt_text = alt_text.replace('[', '').replace(']', '').replace('(', '').replace(')', '')

                        return f"![{alt_text}](images/{image_filename})"
                    else:
                        # 如果关系中没有找到，返回一个占位符
                        return f"![image-{embed_id}](images/missing-{embed_id}.png)"

            # 尝试其他图片元素
            for pic in drawing.findall('.//pic:pic', self.namespaces):
                blip = pic.find('.//a:blip', self.namespaces)
                if blip is not None:
                    embed_id = blip.get(f'{{{self.namespaces["r"]}}}embed')
                    if embed_id:
                        if embed_id in self.relationships:
                            image_filename = self.relationships[embed_id]
                            return f"![image](images/{image_filename})"
                        else:
                            return f"![image-{embed_id}](images/missing-{embed_id}.png)"

            return "<!-- 未找到图片引用 -->"
        except Exception as e:
            return f"<!-- 图片解析错误: {str(e)} -->"

    def _convert_table_to_markdown(self, table):
        """
        将表格转换为Markdown格式，智能处理表头和合并单元格
        """
        try:
            markdown_table = []
            rows = table.findall('.//w:tr', self.namespaces)

            if not rows:
                return []

            # 分析表格结构，包括合并单元格信息
            table_data = []
            merge_map = {}  # 记录合并单元格信息

            for row_idx, row in enumerate(rows):
                cells = row.findall('.//w:tc', self.namespaces)
                row_data = []

                for cell_idx, cell in enumerate(cells):
                    # 提取单元格内容
                    cell_text = self._extract_text_from_paragraph_in_cell(cell)

                    # 清理单元格文本
                    if cell_text:
                        if '![' in cell_text:
                            cell_text = cell_text.strip()
                        else:
                            cell_text = ' '.join(cell_text.split())

                    # 检查合并信息
                    merge_info = self._get_cell_merge_info(cell)

                    # 记录合并信息
                    if merge_info['v_merge'] == 'restart':
                        # 垂直合并开始
                        merge_map[(row_idx, cell_idx)] = {
                            'type': 'v_start',
                            'content': cell_text or " ",
                            'span': 1  # 将在后续计算实际跨度
                        }
                    elif merge_info['v_merge'] == 'continue':
                        # 垂直合并继续
                        # 查找对应的开始单元格
                        for start_row in range(row_idx - 1, -1, -1):
                            if (start_row, cell_idx) in merge_map and merge_map[(start_row, cell_idx)]['type'] == 'v_start':
                                merge_map[(start_row, cell_idx)]['span'] += 1
                                merge_map[(row_idx, cell_idx)] = {
                                    'type': 'v_continue',
                                    'start_row': start_row,
                                    'start_col': cell_idx
                                }
                                break

                    row_data.append(cell_text or " ")

                table_data.append(row_data)

            if not table_data:
                return []

            # 确定最大列数
            max_cols = max(len(row) for row in table_data)

            # 标准化所有行的列数
            for row_data in table_data:
                while len(row_data) < max_cols:
                    row_data.append(" ")

            # 表头始终是第一行，但需要处理其中的图片
            header_row_idx = 0

            # 处理合并单元格：在Markdown中重复内容
            processed_data = []
            for row_idx, row_data in enumerate(table_data):
                processed_row = []
                for cell_idx, cell_content in enumerate(row_data):
                    if (row_idx, cell_idx) in merge_map:
                        merge_info = merge_map[(row_idx, cell_idx)]
                        if merge_info['type'] == 'v_continue':
                            # 这是合并单元格的继续部分
                            start_row = merge_info['start_row']
                            start_col = merge_info['start_col']
                            if (start_row, start_col) in merge_map:
                                original_content = merge_map[(start_row, start_col)]['content']
                                # 如果原始内容是图片，且当前行是第二行（第一个数据行），则显示图片
                                if '![' in original_content and row_idx == 1:
                                    processed_row.append(original_content)
                                elif '![' in original_content:
                                    processed_row.append("↑ 同上")
                                else:
                                    processed_row.append(original_content)
                            else:
                                processed_row.append("↑ 同上")
                        else:
                            # 如果这是合并开始且包含图片
                            if '![' in cell_content:
                                if row_idx == 0:  # 表头行不显示图片
                                    # 提取非图片部分作为表头
                                    import re
                                    text_only = re.sub(r'!\[.*?\]\(.*?\)', '', cell_content).strip()
                                    processed_row.append(text_only or "图片")
                                else:
                                    processed_row.append(cell_content)
                            else:
                                processed_row.append(cell_content)
                    else:
                        processed_row.append(cell_content)
                processed_data.append(processed_row)

            # 过滤掉完全空白的行
            filtered_rows = []
            for i, row_data in enumerate(processed_data):
                # 检查行是否有实际内容
                has_content = any(cell.strip() and cell.strip() not in [" ", "↑ 同上"] for cell in row_data)
                if has_content or i == header_row_idx:  # 保留表头行
                    filtered_rows.append(row_data)

            # 生成表格
            if filtered_rows:
                # 找到表头在过滤后数据中的位置
                actual_header_idx = min(header_row_idx, len(filtered_rows) - 1)

                # 表头
                header_row = filtered_rows[actual_header_idx]
                markdown_table.append("| " + " | ".join(header_row) + " |")
                markdown_table.append("| " + " | ".join(["---"] * max_cols) + " |")

                # 数据行（表头之前和之后的行）
                for i, row_data in enumerate(filtered_rows):
                    if i != actual_header_idx:  # 跳过表头行
                        markdown_table.append("| " + " | ".join(row_data) + " |")

            return markdown_table

        except Exception as e:
            return [f"<!-- 表格解析错误: {str(e)} -->"]

    def _get_cell_merge_info(self, cell):
        """
        获取单元格的合并信息
        """
        merge_info = {
            'h_merge': None,
            'v_merge': None,
            'grid_span': 1
        }

        try:
            tc_pr = cell.find('.//w:tcPr', self.namespaces)
            if tc_pr is not None:
                # 检查水平合并
                h_merge = tc_pr.find('.//w:hMerge', self.namespaces)
                if h_merge is not None:
                    merge_info['h_merge'] = h_merge.get(f'{{{self.namespaces["w"]}}}val', 'continue')

                # 检查垂直合并
                v_merge = tc_pr.find('.//w:vMerge', self.namespaces)
                if v_merge is not None:
                    merge_info['v_merge'] = v_merge.get(f'{{{self.namespaces["w"]}}}val', 'continue')

                # 检查网格跨度
                grid_span = tc_pr.find('.//w:gridSpan', self.namespaces)
                if grid_span is not None:
                    try:
                        merge_info['grid_span'] = int(grid_span.get(f'{{{self.namespaces["w"]}}}val', '1'))
                    except (ValueError, TypeError):
                        merge_info['grid_span'] = 1

        except Exception:
            pass

        return merge_info

    def _extract_text_from_paragraph_in_cell(self, cell):
        """
        从表格单元格中提取文本和图片
        """
        texts = []
        for para in cell.findall('.//w:p', self.namespaces):
            para_parts = []

            # 按顺序处理段落中的所有元素
            for element in para:
                if element.tag.endswith('}r'):  # 文本运行
                    # 处理文本运行中的文本
                    run_text = self._extract_text_from_run(element)
                    if run_text:
                        formatted_text = self._apply_formatting(element, run_text)
                        para_parts.append(formatted_text)

                    # 处理文本运行中的图片
                    run_drawings = element.findall('.//w:drawing', self.namespaces)
                    for drawing in run_drawings:
                        image_md = self._convert_image_to_markdown(drawing, None)
                        if image_md:
                            para_parts.append(image_md)

                    # 处理文本运行中的旧版图片
                    run_picts = element.findall('.//w:pict', self.namespaces)
                    for pict in run_picts:
                        image_md = self._convert_legacy_image(pict, None)
                        if image_md:
                            para_parts.append(image_md)

                elif element.tag.endswith('}drawing'):  # 直接的图片元素
                    image_md = self._convert_image_to_markdown(element, None)
                    if image_md:
                        para_parts.append(image_md)

                elif element.tag.endswith('}pict'):  # 直接的旧版图片
                    image_md = self._convert_legacy_image(element, None)
                    if image_md:
                        para_parts.append(image_md)

            if para_parts:
                # 连接段落部分，图片前后用空格分隔
                para_text = ''
                for i, part in enumerate(para_parts):
                    if i == 0:
                        para_text = part
                    else:
                        # 如果当前或前一个是图片，用空格分隔
                        if part.startswith('![') or para_parts[i-1].startswith('!['):
                            para_text += ' ' + part
                        else:
                            para_text += ' ' + part

                if para_text.strip():
                    # 添加指标链接
                    para_text = self._add_indicator_links(para_text)
                    # 修复图片引用格式问题
                    import re
                    para_text = re.sub(r'\[(\d+)\]\(#indicator-\1\)\(images/([^)]+)\)', r'![\1](images/\2)', para_text)
                    texts.append(para_text.strip())

        result = ' '.join(texts)
        # 保持图片引用的完整性，不要替换换行符
        return result.strip()


class WordToMarkdownGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Word转Markdown工具")
        self.root.geometry("800x600")
        self.root.resizable(True, True)

        # 设置样式
        style = ttk.Style()
        style.theme_use('clam')

        self.converter = WordToMarkdownConverter()
        self.setup_ui()

    def setup_ui(self):
        """
        设置用户界面
        """
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # 标题
        title_label = ttk.Label(main_frame, text="Word文档转Markdown工具",
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))

        # 输入文件选择
        ttk.Label(main_frame, text="选择Word文件:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.input_file_var = tk.StringVar()
        input_entry = ttk.Entry(main_frame, textvariable=self.input_file_var, width=50)
        input_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="浏览",
                  command=self.browse_input_file).grid(row=1, column=2, pady=5)

        # 输出目录选择
        ttk.Label(main_frame, text="输出目录:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.output_dir_var = tk.StringVar()
        output_entry = ttk.Entry(main_frame, textvariable=self.output_dir_var, width=50)
        output_entry.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=5)
        ttk.Button(main_frame, text="浏览",
                  command=self.browse_output_dir).grid(row=2, column=2, pady=5)

        # 转换按钮
        convert_frame = ttk.Frame(main_frame)
        convert_frame.grid(row=3, column=0, columnspan=3, pady=20)

        self.convert_button = ttk.Button(convert_frame, text="开始转换",
                                        command=self.start_conversion,
                                        style='Accent.TButton')
        self.convert_button.pack(side=tk.LEFT, padx=5)

        ttk.Button(convert_frame, text="清空",
                  command=self.clear_fields).pack(side=tk.LEFT, padx=5)

        # 进度条
        self.progress_var = tk.StringVar(value="准备就绪")
        ttk.Label(main_frame, text="状态:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.progress_label = ttk.Label(main_frame, textvariable=self.progress_var)
        self.progress_label.grid(row=4, column=1, sticky=tk.W, padx=(10, 0), pady=5)

        self.progress_bar = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        # 日志区域
        log_frame = ttk.LabelFrame(main_frame, text="转换日志", padding="5")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(20, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)

        self.log_text = scrolledtext.ScrolledText(log_frame, height=15, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 设置默认输出目录
        self.output_dir_var.set(str(Path.cwd() / "output"))

        self.log("程序启动完成，请选择Word文件进行转换。")

    def browse_input_file(self):
        """
        浏览输入文件
        """
        filename = filedialog.askopenfilename(
            title="选择Word文档",
            filetypes=[
                ("Word文档", "*.docx"),
                ("所有文件", "*.*")
            ]
        )
        if filename:
            self.input_file_var.set(filename)
            self.log(f"已选择输入文件: {filename}")

    def browse_output_dir(self):
        """
        浏览输出目录
        """
        dirname = filedialog.askdirectory(title="选择输出目录")
        if dirname:
            self.output_dir_var.set(dirname)
            self.log(f"已选择输出目录: {dirname}")

    def clear_fields(self):
        """
        清空输入字段
        """
        self.input_file_var.set("")
        self.output_dir_var.set(str(Path.cwd() / "output"))
        self.progress_var.set("准备就绪")
        self.log_text.delete(1.0, tk.END)
        self.log("字段已清空。")

    def log(self, message):
        """
        添加日志消息
        """
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_message = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_message)
        self.log_text.see(tk.END)
        self.root.update_idletasks()

    def update_progress(self, message):
        """
        更新进度信息
        """
        self.progress_var.set(message)
        self.log(message)
        self.root.update_idletasks()

    def start_conversion(self):
        """
        开始转换过程
        """
        input_file = self.input_file_var.get().strip()
        output_dir = self.output_dir_var.get().strip()

        # 验证输入
        if not input_file:
            messagebox.showerror("错误", "请选择要转换的Word文件！")
            return

        if not os.path.exists(input_file):
            messagebox.showerror("错误", "选择的Word文件不存在！")
            return

        if not output_dir:
            messagebox.showerror("错误", "请选择输出目录！")
            return

        # 检查文件扩展名
        if not input_file.lower().endswith('.docx'):
            messagebox.showerror("错误", "请选择.docx格式的Word文件！")
            return

        # 禁用转换按钮
        self.convert_button.config(state='disabled')
        self.progress_bar.start()

        # 在新线程中执行转换
        conversion_thread = threading.Thread(
            target=self.perform_conversion,
            args=(input_file, output_dir)
        )
        conversion_thread.daemon = True
        conversion_thread.start()

    def perform_conversion(self, input_file, output_dir):
        """
        执行转换过程
        """
        try:
            self.update_progress("开始转换...")

            # 执行转换
            output_file = self.converter.convert_word_to_markdown(
                input_file, output_dir, self.update_progress
            )

            # 转换完成
            self.root.after(0, self.conversion_completed, output_file)

        except Exception as e:
            error_msg = f"转换失败: {str(e)}"
            self.root.after(0, self.conversion_failed, error_msg)

    def conversion_completed(self, output_file):
        """
        转换完成处理
        """
        self.progress_bar.stop()
        self.convert_button.config(state='normal')
        self.progress_var.set("转换完成！")

        self.log(f"转换成功完成！")
        self.log(f"输出文件: {output_file}")
        self.log(f"图片已保存到: {Path(output_file).parent / 'images'}")

        # 询问是否打开输出目录
        if messagebox.askyesno("转换完成",
                              f"转换成功完成！\n\n输出文件: {output_file}\n\n是否打开输出目录？"):
            try:
                import subprocess
                import platform

                output_dir = str(Path(output_file).parent)
                if platform.system() == "Windows":
                    subprocess.run(["explorer", output_dir])
                elif platform.system() == "Darwin":  # macOS
                    subprocess.run(["open", output_dir])
                else:  # Linux
                    subprocess.run(["xdg-open", output_dir])
            except Exception as e:
                self.log(f"无法打开输出目录: {str(e)}")

    def conversion_failed(self, error_msg):
        """
        转换失败处理
        """
        self.progress_bar.stop()
        self.convert_button.config(state='normal')
        self.progress_var.set("转换失败")

        self.log(error_msg)
        messagebox.showerror("转换失败", error_msg)


def main():
    """
    主程序入口
    """
    try:
        # 创建主窗口
        root = tk.Tk()

        # 设置窗口图标（如果有的话）
        try:
            # root.iconbitmap('icon.ico')  # 如果有图标文件
            pass
        except:
            pass

        # 创建应用程序
        WordToMarkdownGUI(root)

        # 运行主循环
        root.mainloop()

    except Exception as e:
        print(f"程序启动失败: {str(e)}")
        input("按回车键退出...")


if __name__ == "__main__":
    main()
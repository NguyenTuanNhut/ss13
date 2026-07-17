import os
import re

def parse_markdown_to_html(md_text):
    lines = md_text.split('\n')
    html_out = []
    
    in_code_block = False
    code_content = []
    code_lang = ""
    
    in_table = False
    table_rows = []
    
    in_list = False
    list_items = []
    
    in_p = False
    p_content = []
    
    def flush_p():
        nonlocal in_p, p_content
        if in_p:
            text = " ".join(p_content).strip()
            if text:
                # Thay thế inline markdown trong paragraph
                text = parse_inline(text)
                html_out.append(f"<p>{text}</p>")
            p_content = []
            in_p = False

    def flush_list():
        nonlocal in_list, list_items
        if in_list:
            html_out.append("<ul>")
            for item in list_items:
                html_out.append(f"  <li>{parse_inline(item)}</li>")
            html_out.append("</ul>")
            list_items = []
            in_list = False

    def flush_table():
        nonlocal in_table, table_rows
        if in_table:
            if len(table_rows) > 0:
                html_out.append("<table>")
                
                # Check if second row is a separator (like |---|---|)
                has_separator = False
                if len(table_rows) > 1:
                    second_row = table_rows[1].strip()
                    if re.match(r'^\|?\s*(:?-+:?\s*\|)+\s*(:?-+:?\s*)?$', second_row):
                        has_separator = True
                
                start_row_idx = 0
                if has_separator:
                    # Row 0 is header
                    header_cols = [col.strip() for col in table_rows[0].split('|')[1:-1]]
                    html_out.append("  <thead>")
                    html_out.append("    <tr>")
                    for col in header_cols:
                        html_out.append(f"      <th>{parse_inline(col)}</th>")
                    html_out.append("    </tr>")
                    html_out.append("  </thead>")
                    html_out.append("  <tbody>")
                    start_row_idx = 2
                else:
                    html_out.append("  <tbody>")
                    
                for r_idx in range(start_row_idx, len(table_rows)):
                    row = table_rows[r_idx]
                    cols = [col.strip() for col in row.split('|')[1:-1]]
                    html_out.append("    <tr>")
                    for col in cols:
                        html_out.append(f"      <td>{parse_inline(col)}</td>")
                    html_out.append("    </tr>")
                
                html_out.append("  </tbody>")
                html_out.append("</table>")
            table_rows = []
            in_table = False

    def parse_inline(text):
        # Escape HTML special characters
        text = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        
        # Images: ![Alt](url)
        text = re.sub(r'!\[(.*?)\]\((.*?)\)', r'<img src="\2" alt="\1">', text)
        
        # Links: [Text](url)
        text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', text)
        
        # Bold: **text**
        text = re.sub(r'\*\*(.*?)\*\* ', r'<strong>\1</strong> ', text)
        text = re.sub(r'\*\*(.*?)\*\*$', r'<strong>\1</strong>', text)
        text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
        
        # Emphasis: *text*
        text = re.sub(r'\*(.*?)\* ', r'<em>\1</em> ', text)
        text = re.sub(r'\*(.*?)\*$', r'<em>\1</em>', text)
        text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
        
        # Inline code: `code`
        text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
        
        return text

    idx = 0
    while idx < len(lines):
        line = lines[idx]
        stripped = line.strip()
        
        # 1. Xử lý Code Block
        if stripped.startswith("```"):
            flush_p()
            flush_list()
            flush_table()
            if in_code_block:
                # Kết thúc code block
                code_text = "\n".join(code_content)
                # Escape code
                code_text = code_text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
                html_out.append(f'<pre><code class="{code_lang}">{code_text}</code></pre>')
                code_content = []
                in_code_block = False
            else:
                # Bắt đầu code block
                in_code_block = True
                code_lang = stripped[3:].strip()
            idx += 1
            continue
            
        if in_code_block:
            code_content.append(line)
            idx += 1
            continue
            
        # 2. Xử lý Table
        if stripped.startswith("|"):
            flush_p()
            flush_list()
            in_table = True
            table_rows.append(line)
            idx += 1
            continue
        elif in_table:
            flush_table()
            
        # 3. Xử lý Lists
        if stripped.startswith("- ") or stripped.startswith("* "):
            flush_p()
            flush_table()
            in_list = True
            list_items.append(stripped[2:])
            idx += 1
            continue
        elif in_list:
            flush_list()
            
        # 4. Xử lý Headings
        if stripped.startswith("#"):
            flush_p()
            flush_table()
            flush_list()
            match = re.match(r'^(#{1,6})\s+(.*)$', stripped)
            if match:
                level = len(match.group(1))
                title = parse_inline(match.group(2))
                html_out.append(f"<h{level}>{title}</h{level}>")
            idx += 1
            continue
            
        # 5. Xử lý Horizontal Rule (---)
        if stripped == "---":
            flush_p()
            flush_table()
            flush_list()
            html_out.append("<hr>")
            idx += 1
            continue
            
        # 6. Xử lý dòng trống
        if not stripped:
            flush_p()
            idx += 1
            continue
            
        # 7. Mặc định là Paragraph
        flush_table()
        flush_list()
        in_p = True
        p_content.append(line)
        idx += 1

    # Dọn dẹp các khối còn sót lại ở cuối file
    flush_p()
    flush_list()
    flush_table()
    
    return "\n".join(html_out)

def convert_md_to_html(md_path, html_path):
    print(f"Đang đọc file Markdown từ: {md_path}")
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Chuyển đổi bằng Parser thuần tự viết (không phụ thuộc thư viện ngoài)
    html_body = parse_markdown_to_html(md_content)

    # CSS cao cấp cho tài liệu System Design chuyên nghiệp
    css_style = """
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    :root {
        --primary-color: #1e3a8a;
        --secondary-color: #2563eb;
        --text-color: #1f2937;
        --bg-color: #ffffff;
        --border-color: #e5e7eb;
        --code-bg: #f3f4f6;
    }
    
    body {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        color: var(--text-color);
        background-color: var(--bg-color);
        line-height: 1.6;
        max-width: 850px;
        margin: 0 auto;
        padding: 40px 20px;
    }
    
    h1, h2, h3, h4 {
        color: var(--primary-color);
        font-weight: 700;
        margin-top: 1.5em;
        margin-bottom: 0.5em;
    }
    
    h1 {
        font-size: 2.2em;
        border-bottom: 2px solid var(--primary-color);
        padding-bottom: 10px;
        text-align: center;
        margin-bottom: 1.5em;
    }
    
    h2 {
        font-size: 1.6em;
        border-bottom: 1px solid var(--border-color);
        padding-bottom: 5px;
        margin-top: 2em;
    }
    
    h3 {
        font-size: 1.25em;
        color: var(--secondary-color);
    }
    
    p {
        margin-bottom: 1.2em;
        text-align: justify;
    }
    
    /* Cấu trúc bảng (Data Dictionary) */
    table {
        width: 100%;
        border-collapse: collapse;
        margin: 20px 0;
        font-size: 0.95em;
    }
    
    th, td {
        border: 1px solid var(--border-color);
        padding: 10px 12px;
        text-align: left;
    }
    
    th {
        background-color: #f8fafc;
        color: var(--primary-color);
        font-weight: 600;
    }
    
    tr:nth-child(even) {
        background-color: #f8fafc;
    }
    
    /* Code blocks & APIs */
    pre {
        background-color: var(--code-bg);
        border: 1px solid var(--border-color);
        border-radius: 6px;
        padding: 15px;
        overflow-x: auto;
        font-family: Consolas, Monaco, "Andale Mono", monospace;
        font-size: 0.9em;
    }
    
    code {
        font-family: Consolas, Monaco, "Andale Mono", monospace;
        background-color: var(--code-bg);
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 0.9em;
    }
    
    pre code {
        background-color: transparent;
        padding: 0;
    }
    
    /* Hình ảnh sơ đồ */
    img {
        max-width: 100%;
        height: auto;
        display: block;
        margin: 20px auto;
        border: 1px solid var(--border-color);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        border-radius: 8px;
        padding: 10px;
        background-color: white;
    }
    
    /* Horizontal lines */
    hr {
        border: 0;
        height: 1px;
        background: var(--border-color);
        margin: 30px 0;
    }
    
    /* In ấn xuất sắc */
    @media print {
        body {
            padding: 0;
            max-width: 100%;
            font-size: 12pt;
        }
        h1, h2, h3 {
            page-break-after: avoid;
        }
        pre, table, img {
            page-break-inside: avoid;
        }
        h2 {
            page-break-before: always;
        }
    }
    """

    full_html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tài liệu Đặc tả Yêu cầu Phần mềm (SRS) - Hệ thống K-POS</title>
    <style>
        {css_style}
    </style>
</head>
<body>
    {html_body}
</body>
</html>
"""

    print(f"Đang ghi file HTML sang: {html_path}")
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print("-> Chuyển đổi thành công!")

def main():
    workspace_dir = os.path.dirname(os.path.abspath(__file__))
    md_path = os.path.join(workspace_dir, "System_Design_SRS_Final.md")
    html_path = os.path.join(workspace_dir, "System_Design_SRS.html")
    
    if not os.path.exists(md_path):
        print(f"LỖI: Không tìm thấy file {md_path}")
        return

    convert_md_to_html(md_path, html_path)
    
    print("\n--- HƯỚNG DẪN TẠO FILE PDF ĐẸP MẮT ---")
    print("1. Mở file 'System_Design_SRS.html' bằng trình duyệt web (Chrome, Edge, Safari...).")
    print("2. Nhấn tổ hợp phím Ctrl + P (hoặc Cmd + P trên Mac) để mở hộp thoại in.")
    print("3. Chọn điểm đến (Destination) là 'Save as PDF' (Lưu dưới dạng PDF).")
    print("4. Tại mục 'More settings' (Cài đặt thêm), tích chọn 'Background graphics' (Đồ họa nền) và bỏ tích 'Headers and footers' (Tiêu đề đầu trang và chân trang).")
    print("5. Nhấn 'Save' (Lưu) và lưu thành file 'System_Design_SRS.pdf'.")

if __name__ == "__main__":
    main()

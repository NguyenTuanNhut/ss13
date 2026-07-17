import os
import re
import base64
import json
import urllib.request
import urllib.error
import ssl

# Bypass SSL certificate verification for Windows environments
ssl._create_default_https_context = ssl._create_unverified_context

def render_mermaid_to_png(mermaid_code, output_path):
    print(f"Đang render sơ đồ sang: {output_path} ...")
    # Tạo JSON cấu hình cho mermaid.ink
    payload = {
        "code": mermaid_code,
        "mermaid": {
            "theme": "default"
        }
    }
    
    # Mã hóa sang base64
    json_str = json.dumps(payload)
    b64_bytes = base64.b64encode(json_str.encode('utf-8'))
    b64_str = b64_bytes.decode('utf-8')
    
    # URL của API mermaid.ink
    url = f"https://mermaid.ink/img/{b64_str}"
    
    # Thực hiện tải file ảnh từ API
    try:
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req, timeout=15) as response:
            with open(output_path, 'wb') as out_file:
                out_file.write(response.read())
        print(f"-> Đã tải thành công ảnh: {output_path}")
        return True
    except urllib.error.URLError as e:
        print(f"-> LỖI khi tải ảnh từ API: {e}")
        return False
    except Exception as e:
        print(f"-> LỖI hệ thống: {e}")
        return False

def main():
    workspace_dir = os.path.dirname(os.path.abspath(__file__))
    srs_path = os.path.join(workspace_dir, "System_Design_SRS.md")
    final_srs_path = os.path.join(workspace_dir, "System_Design_SRS_Final.md")
    images_dir = os.path.join(workspace_dir, "images")
    
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
        print(f"Đã tạo thư mục lưu ảnh: {images_dir}")
        
    if not os.path.exists(srs_path):
        print(f"LỖI: Không tìm thấy file {srs_path}")
        return

    with open(srs_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Tìm các khối mã Mermaid
    # Regex tìm các block ```mermaid ... ```
    mermaid_blocks = re.findall(r'```mermaid\s*(.*?)\s*```', content, re.DOTALL)
    
    if not mermaid_blocks:
        print("Không tìm thấy sơ đồ Mermaid nào trong file.")
        return

    print(f"Tìm thấy {len(mermaid_blocks)} sơ đồ Mermaid cần render.")
    
    diagram_names = ["use_case_diagram", "erd_diagram", "sequence_diagram"]
    
    # Thay thế các block bằng ảnh tương ứng
    new_content = content
    for idx, code in enumerate(mermaid_blocks):
        name = diagram_names[idx] if idx < len(diagram_names) else f"diagram_{idx+1}"
        image_filename = f"{name}.png"
        image_path = os.path.join(images_dir, image_filename)
        
        success = render_mermaid_to_png(code.strip(), image_path)
        
        if success:
            # Tạo đường dẫn tương đối để ghi vào file Markdown
            relative_image_path = f"images/{image_filename}"
            # Thay thế khối mã bằng cú pháp hình ảnh markdown
            # Cần escape regex code gốc để replace chính xác
            pattern = r'```mermaid\s*' + re.escape(code.strip()) + r'\s*```'
            new_content = re.sub(pattern, f"![{name.replace('_', ' ').title()}]({relative_image_path})", new_content, flags=re.DOTALL)
        else:
            print(f"Không thể render sơ đồ thứ {idx+1}. Giữ nguyên mã nguồn Mermaid.")
            
    # Ghi nội dung mới ra file System_Design_SRS_Final.md
    with open(final_srs_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"\nHOÀN THÀNH! Bản đặc tả cuối cùng đã được ghi vào: {final_srs_path}")
    print("Các sơ đồ đã được tự động tải về thư mục 'images' và nhúng vào file Markdown mới.")

if __name__ == "__main__":
    main()

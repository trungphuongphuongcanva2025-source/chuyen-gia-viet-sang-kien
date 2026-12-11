# -*- coding: utf-8 -*-
"""
scripts/sgk_extractor.py
Công cụ hỗ trợ rà soát, trích xuất và tra cứu dữ liệu từ file Sách giáo khoa (PDF)
Giúp Trợ lý "CHUYÊN GIA VIẾT SÁNG KIẾN" lấy chính xác ngữ liệu, bài học, trang sách,
từ ngữ, âm vần, bài đọc để làm ví dụ minh chứng 100% có thật trong SGK,
tuyệt đối không bịa đặt số liệu hay nội dung bài học.
"""

import sys
import os
import re

def extract_text_from_pdf(pdf_path, max_pages=None):
    """Trích xuất toàn bộ hoặc một số trang text từ file PDF."""
    try:
        import pypdf
        reader = pypdf.PdfReader(pdf_path)
        total_pages = len(reader.pages)
        limit = total_pages if max_pages is None else min(max_pages, total_pages)
        
        pages_content = []
        for i in range(limit):
            page = reader.pages[i]
            text = page.extract_text() or ""
            pages_content.append((i + 1, text))
        return pages_content
    except Exception as e:
        print(f"Lỗi khi đọc file PDF {pdf_path}: {e}")
        return []

def search_keywords_in_sgk(pdf_path, keywords, context_lines=3):
    """
    Tìm kiếm từ khóa trong SGK (ví dụ tên bài, âm, vần, bài tập, câu chuyện)
    và trả về số trang cùng ngữ cảnh trích đoạn.
    """
    pages_content = extract_text_from_pdf(pdf_path)
    results = []
    
    for page_num, text in pages_content:
        lines = text.split('\n')
        for i, line in enumerate(lines):
            for kw in keywords:
                if re.search(r'\b' + re.escape(kw) + r'\b', line, re.IGNORECASE):
                    start = max(0, i - context_lines)
                    end = min(len(lines), i + context_lines + 1)
                    snippet = '\n'.join(lines[start:end])
                    results.append({
                        'page': page_num,
                        'keyword': kw,
                        'line': line.strip(),
                        'context': snippet.strip()
                    })
                    break
    return results

def list_all_lessons_in_sgk(pdf_path):
    """Quét và liệt kê danh sách các bài học (Bài 1, Bài 2...) trong SGK."""
    pages_content = extract_text_from_pdf(pdf_path)
    lessons = []
    pattern = re.compile(r'^(Bài\s+\d+[:\s\-\–].*)$', re.IGNORECASE | re.MULTILINE)
    
    for page_num, text in pages_content:
        matches = pattern.findall(text)
        for m in matches:
            clean_m = m.strip()
            if len(clean_m) > 5 and len(clean_m) < 80:
                lessons.append((page_num, clean_m))
    return lessons

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Sử dụng: python sgk_extractor.py <path_to_pdf> [keyword1,keyword2,...]")
        sys.exit(0)
    
    pdf_file = sys.argv[1]
    if len(sys.argv) >= 3:
        kws = [k.strip() for k in sys.argv[2].split(',')]
        res = search_keywords_in_sgk(pdf_file, kws)
        print(f"Tìm thấy {len(res)} kết quả:")
        for r in res[:10]:
            print(f"- Trang {r['page']} (Từ khóa '{r['keyword']}'): {r['line']}")
    else:
        lessons = list_all_lessons_in_sgk(pdf_file)
        print(f"Tìm thấy {len(lessons)} bài học trong SGK:")
        for p, l in lessons[:20]:
            print(f"- Trang {p}: {l}")

import fitz
import re

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
doc = fitz.open(pdf_path)

print("TOC:")
for i in range(len(doc)):
    page = doc[i]
    blocks = page.get_text("blocks")
    for b in blocks:
        text = b[4].strip().replace('\n', '')
        if re.match(r'^[一二三四五六七八]\s*[、　].*$', text):
            print(f"Page {i+1}, y0={b[1]:.1f}: {text}")

import fitz

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
doc = fitz.open(pdf_path)

pages_to_check = [17, 19, 20, 21, 23, 25, 28, 29]
for page_num in pages_to_check:
    print(f"--- Page {page_num} ---")
    page = doc[page_num - 1] # 0-indexed
    blocks = page.get_text("blocks")
    for b in blocks:
        text = b[4].strip().replace('\n', ' ')
        if "表" in text or "注" in text or "说明" in text or "模型" in text or "控制变量" in text:
            print(f"y0: {b[1]:.1f}, y1: {b[3]:.1f} | {text[:50]}")


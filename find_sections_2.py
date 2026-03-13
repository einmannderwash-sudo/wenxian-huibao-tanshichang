import fitz

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
doc = fitz.open(pdf_path)

prefixes = ["一、", "二、", "三、", "四、", "五、", "六、", "七、", "八、"]

for i in range(len(doc)):
    page = doc[i]
    for b in page.get_text("blocks"):
        t = b[4].strip()
        for p in prefixes:
            if t.startswith(p):
                print(f"Page {i+1}, y0={b[1]:.1f}: {t.replace(chr(10), ' ')[:40]}")

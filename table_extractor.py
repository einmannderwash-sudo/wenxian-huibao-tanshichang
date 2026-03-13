import fitz
import os
import re

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
out_dir = '/Users/econ_cyl/Desktop/碳市场/assets'
os.makedirs(out_dir, exist_ok=True)
doc = fitz.open(pdf_path)

tables = {
    16: ["表 1", "table_1"],
    18: ["表 2", "table_2"],
    19: ["表 3", "table_3_4"], # Page 20 has table 3 and 4
    20: ["表 5", "table_5"],
    22: ["表 6", "table_6_7"], # Page 23 has table 6 and 7
    24: ["表 8", "table_8"], # Page 25 has table 8
    27: ["表 9", "table_9"], # Page 28 has table 9
    28: ["表 10", "table_10"] # Page 29 has table 10
}

for page_idx, (table_prefix, out_name) in tables.items():
    page = doc[page_idx]
    blocks = page.get_text("blocks")
    
    # Find the block containing the table prefix
    start_y = 0
    end_y = page.rect.height
    for b in blocks:
        text = b[4].replace(" ", "")
        if table_prefix.replace(" ", "") in text:
            start_y = b[1] - 10
            break
            
    if start_y > 0:
        # Try to find the end of the table
        # Tables usually end with "注：" or "说明："
        for b in blocks:
            if b[1] > start_y:
                text = b[4].replace(" ", "")
                if text.startswith("注：") or text.startswith("注:") or text.startswith("说明："):
                    end_y = b[3] + 10
                    break
                    
        # If no note is found, just crop the rest of the page or a fixed height
        if end_y == page.rect.height:
            end_y = min(start_y + 400, page.rect.height)
            
        crop_rect = fitz.Rect(0, start_y, page.rect.width, end_y)
        pix = page.get_pixmap(dpi=200, clip=crop_rect)
        img_path = os.path.join(out_dir, f'{out_name}.png')
        pix.save(img_path)
        print(f'Cropped and saved {img_path} from page {page_idx+1} (y: {start_y} to {end_y})')
    else:
        print(f'Could not find {table_prefix} on page {page_idx+1}')


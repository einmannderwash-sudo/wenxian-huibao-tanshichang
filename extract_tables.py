import fitz
import os

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
out_dir = '/Users/econ_cyl/Desktop/碳市场/assets'
os.makedirs(out_dir, exist_ok=True)
doc = fitz.open(pdf_path)

# (page_index, y0, y1, filename)
tables = [
    (16, 520, 750, "table_1"),
    (18, 250, 610, "table_2"),
    (19, 195, 410, "table_3"),
    (19, 440, 610, "table_4"),
    (20, 125, 600, "table_5"),
    (22, 175, 370, "table_6"),
    (23, 335, 560, "table_7"),
    (24, 330, 630, "table_8"),
    (28, 160, 360, "table_9"),
    (29, 205, 680, "table_10"),
]

for page_idx, y0, y1, out_name in tables:
    page = doc[page_idx]
    crop_rect = fitz.Rect(0, y0, page.rect.width, y1)
    
    # Render with high DPI for clarity
    pix = page.get_pixmap(dpi=250, clip=crop_rect)
    img_path = os.path.join(out_dir, f'{out_name}.png')
    pix.save(img_path)
    print(f'Cropped and saved {img_path} from page {page_idx+1}')

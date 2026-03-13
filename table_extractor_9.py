import fitz
import os

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
out_dir = '/Users/econ_cyl/Desktop/碳市场/assets'
doc = fitz.open(pdf_path)

page = doc[28]
blocks = page.get_text("blocks")
start_y = 0
for b in blocks:
    if '表 9' in b[4] or '表9' in b[4]:
        start_y = b[1] - 10
        break
        
crop_rect = fitz.Rect(0, start_y, page.rect.width, start_y + 400)
pix = page.get_pixmap(dpi=200, clip=crop_rect)
img_path = os.path.join(out_dir, f'table_9.png')
pix.save(img_path)
print(f'Cropped and saved {img_path} from page 29')

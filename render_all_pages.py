import fitz
import os

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
out_dir = '/Users/econ_cyl/Desktop/碳市场/assets/pages'
os.makedirs(out_dir, exist_ok=True)

doc = fitz.open(pdf_path)

# Extract pages 0 to 30 (which covers intro to conclusion, omitting references on 31)
for i in range(31):
    page = doc[i]
    
    # We want to crop out the header (e.g. "世界经济 2026年第2期" around y=45) 
    # and footer (page number around y=700). 
    # Let's inspect typical page size: usually A4 (595x842) or similar.
    # Let's just crop top 60 pts and bottom 60 pts.
    rect = page.rect
    crop_rect = fitz.Rect(0, 60, rect.width, rect.height - 60)
    
    # Use dpi=200 for good readability while scrolling
    pix = page.get_pixmap(dpi=200, clip=crop_rect)
    
    img_path = os.path.join(out_dir, f'page_{i+1}.png')
    pix.save(img_path)
    print(f'Saved full page {i+1}')

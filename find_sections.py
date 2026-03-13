import fitz

pdf_path = '/Users/econ_cyl/Desktop/碳市场/碳市场建设与企业要素错配：理论机制与中国经验_李鹏.pdf'
doc = fitz.open(pdf_path)

headings = [
    "一、 引言", "一、引言",
    "二、 相关研究进展", "二、相关研究进展",
    "三、 理论模型构建", "三、理论模型构建",
    "四、 经验分析识别策略", "四、经验分析识别策略",
    "五、 基准回归", "五、基准回归",
    "六、 机制检验与稳健性讨论", "六、 机制与稳健性检验", "六、机制",
    "七、 异质性", "七、 企业微观和宏观制度的异质性讨论", "七、企业微观和宏观层面的异质性分析",
    "八、 结论与启示", "八、结论"
]

for i in range(len(doc)):
    page = doc[i]
    text = page.get_text("text")
    for b in page.get_text("blocks"):
        t = b[4].strip().replace('\n', '')
        for h in headings:
            if t.startswith(h):
                print(f"Page {i+1}: {t[:30]}")

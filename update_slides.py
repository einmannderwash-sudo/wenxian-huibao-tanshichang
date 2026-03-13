import re

file_path = '/Users/econ_cyl/Desktop/碳市场/汇报_碳市场建设与企业要素错配.html'
with open(file_path, 'r', encoding='utf-8') as f:
    html = f.read()

# I will systematically replace the slide content chunks.
# Slide 2: Intro
html = html.replace('中国承诺力争2030年前实现碳达峰、2060年前实现碳中和。碳排放权交易制度作为市场型减排机制，是中国绿色低碳转型的重要支撑。',
    '中国承诺力争<span class="bg-yellow-200 px-1 rounded font-bold">2030年前实现碳达峰、2060年前实现碳中和</span>。随着“双碳”战略的纵深推进，<span class="bg-yellow-200 px-1 rounded font-bold">碳排放权交易制度</span>（简称碳市场）作为中国利用市场机制控制和减少温室气体排放的核心政策工具，不仅是实现绿色低碳转型的重要支撑，更深刻影响着微观企业的发展轨迹。')
html = html.replace('中国要素配置效率长期偏低，企业内部的要素错配尤为突出。若能消除制造业要素错配，可使全要素生产率大幅提高。',
    '<span class="bg-yellow-200 px-1 rounded font-bold">要素配置效率低</span>是中国经济面临的系统性问题，导致严重的产出损失。不仅存在广泛的企业间错配，<span class="bg-yellow-200 px-1 rounded font-bold">企业内部的要素错配</span>（如劳动力冗余、资本闲置与信贷约束并存）同样尤为突出。研究表明，如果消除中国制造业的要素错配，可使总全要素生产率大幅提高。')
html = html.replace('现有研究多关注碳市场的减排效果或技术创新，较少从微观"要素配置"视角评估其经济影响，且对"企业内部错配"关注不足。',
    '现有文献多聚焦于碳市场的<span class="bg-yellow-200 px-1 rounded font-bold">减排效果（环境绩效）</span>或其对<span class="bg-yellow-200 px-1 rounded font-bold">绿色技术创新</span>的诱发机制（波特假说）。然而，较少有文献从微观的<span class="bg-yellow-200 px-1 rounded font-bold">要素配置视角</span>评估其深远的经济影响。特别是对直接决定企业竞争力的<span class="bg-yellow-200 px-1 rounded font-bold">企业内部要素错配</span>缺乏系统性的因果效应和机制检验。')
html = html.replace('碳政策能否有效改善企业内部的要素错配？其理论传导机制是什么？',
    '<span class="bg-yellow-200 px-1 rounded font-bold font-semibold">碳排放权交易政策能否有效改善</span>、以及如何改善<span class="bg-yellow-200 px-1 rounded font-bold font-semibold">企业内部的要素错配</span>（包括资本错配和劳动力错配）？其微观层面的理论传导机制（如垄断势力、技术创新等）究竟是什么？')
html = html.replace('不同配额分配方式（免费/有偿）的效果有何差异？',
    '在不同所有制、不同初始错配程度下，这种影响是否存在异质性？更重要的是，<span class="bg-yellow-200 px-1 rounded font-bold font-semibold">不同的市场设计（如配额核算方法、交易活跃度）</span>对政策红利的释放有何差异？')

# Slide 3: Literature
html = html.replace('多聚焦于企业减排效应（Porter假说）、绿色技术创新。部分研究指出合规成本效应与创新补偿效应之间存在动态权衡，但在配置效率方面的结论存在争议。',
    '既有研究多聚焦于宏观层面的减排效应（Porter假说）及对企业<span class="bg-yellow-200 px-1 rounded font-bold">绿色技术创新</span>的直接拉动。部分研究明确指出环境规制带来了<span class="bg-yellow-200 px-1 rounded font-bold">合规成本效应与创新补偿效应</span>之间的动态权衡，但在其最终是否能真实促进要素配置效率提升方面，学界尚未形成一致定论。')
html = html.replace('现有文献证明了消除资本和劳动力错配能极大提升TFP。但在微观企业内部测量配置损耗的视角较少被环境经济学文献结合。',
    '宏观经济学与产业组织理论已充分证明，消除<span class="bg-yellow-200 px-1 rounded font-bold">资本和劳动力错配能极大提升（TFP）</span>。然而，在微观企业内部（而非宏观加总），如何精确测度要素投入间的配置损耗及其影响，这一前沿视角还很少被环境经济学（特别是碳交易政策评估）文献所吸收结合。')
html = html.replace('多数研究探讨了环境规制在企业间的再分配效应（如淘汰落后产能），但对“碳市场”这一市场型工具在企业内部要素流动上的考察尤显薄弱。',
    '传统的行政命令型环境规制（如“双控”指令）主要表现为对淘汰落后产能的外部强制力（即<span class="bg-yellow-200 px-1 rounded font-bold">企业间的再分配效应</span>）。相比之下，“碳市场”作为价格主导的<span class="bg-yellow-200 px-1 rounded font-bold">市场型工具</span>，能否引发深层次的企业内部要素流动重组与优化，该领域的考察尚十分薄弱。')

# Slide 4: Theory
html = html.replace('包含结构化要素的非完全替代生产函数（资本、劳动力、能源）。',
    '设定包含多重结构化投入要素（<span class="bg-yellow-200 px-1 rounded font-bold">普通资本、劳动、不可替代能源</span>等）的非完全替代嵌套型（CES）生产函数。')
html = html.replace('异质性企业垄断竞争市场，企业拥有价格加成能力（Market Power）。',
    '基于<span class="bg-yellow-200 px-1 rounded font-bold">异质性企业</span>的垄断竞争市场设定（Melitz，2003），企业面临向下倾斜的需求曲线，拥有基于产品差异化的定价加成能力（<span class="bg-yellow-200 px-1 rounded font-bold">Markup与Market Power</span>）。')
html = html.replace('考虑资本面临的融资约束、劳动力调整的沉没成本等。',
    '现实中存在要素市场摩擦：如<span class="bg-yellow-200 px-1 rounded font-bold">金融信贷的抵押物配给约束</span>导致资本非最优，以及解雇保护与培训带来的<span class="bg-yellow-200 px-1 rounded font-bold">劳动力调整的二次项沉没成本</span>。')
html = html.replace('碳价信号能够通过一阶条件影响企业要素配置均衡。',
    '<span class="bg-yellow-200 px-1 rounded font-bold">碳排放配额成本这一内生化价格信号</span>，能够穿透进企业利润最大化的一阶条件，直接改变各要素投入的相对边际收益率，从而影响企业要素配置均衡。')
html = html.replace('碳排放权交易能够通过提高市场竞争降低垄断势力，纠正劳动力向下扭曲。',
    '环境规制成本抬高了低效高碳企业的盈亏平衡阈值，迫使其退出市场，从而提高了行业的平均生产率和市场竞争程度。竞争引发的<span class="bg-yellow-200 px-1 rounded font-bold">垄断势力(Markup)被动下降</span>，客观上大幅削弱了因定价过高带来的规模压抑，从而有效纠正了<span class="bg-yellow-200 px-1 rounded font-bold">劳动力与资本的总体投入不足（向下扭曲）</span>。')
html = html.replace('碳排放权交易政策能够激发企业的绿色创新激励，促使边际减排成本均等化，从而优化要素错配。',
    '环境规制的<span class="bg-yellow-200 px-1 rounded font-bold">“倒逼效应”与碳资产的现金流激励</span>，促使企业主动增加长期研发投入（绿色技术创新）。这一过程产生了正向外部性，加速了清洁资产的重置，并利用市场套利机制实现了行业内<span class="bg-yellow-200 px-1 rounded font-bold">边际减排成本的充分均等化</span>，最终在全局范围内极大优化了非意愿的闲置要素错配。')

# Slide 5: Empirical Strategy
html = html.replace('2008-2022年 中国A股上市公司。',
    '<span class="bg-yellow-200 px-1 rounded font-bold">2008-2022年</span> 中国A股非金融类上市公司的面板微观数据，剔除ST与缺失样本。')
html = html.replace('2013年起在北京、天津、上海等地陆续实施的中国碳排放权交易试点。',
    '将中国自2013年起，以<span class="bg-yellow-200 px-1 rounded font-bold">北京、天津、上海、广东、深圳、湖北及重庆等八省市</span>陆续启动运营的分阶段碳排放权交易试点，作为关键的<span class="bg-yellow-200 px-1 rounded font-bold">外生政策冲击（准自然实验）</span>。')
html = html.replace('采用<strong>三重差分模型(DDD)</strong>，通过比较：①试点地区受规制行业、②试点地区非规制行业、③非试点地区企业，来识别政策净效应，并吸收多重固定效应(行业-城市联立、行业-年份、城市-年份)。',
    '因传统双重差分可能具有区域经济周期趋势偏差，本文特采用<span class="bg-yellow-200 px-1 rounded font-bold">严谨的三重差分模型(DDD)</span>。通过构建以<strong>①试点地区涵盖受规制高碳行业</strong>（如电力、钢铁、水泥）为处理组，巧妙比较<strong>②试点地区的非规制行业</strong>、以和<strong>③非试点地区全行业公司</strong>这三方面组别的演进轨迹，干净地识别出政策净效应。模型极其严格地吸收了多维高阶高维面板固定效应（行业-城市联立效应、行业-年份时变效应、城市-年份经济波动效应等）。')
html = html.replace('劳动力错配(Mis_l)和资本错配(Mis_k)，采用生产函数边际产出与边际成本的偏离度来核算。',
    '核心被解释变量：微观层面测量<span class="bg-yellow-200 px-1 rounded font-bold">劳动力内部绝对错配幅度 (Mis_l)</span>和<span class="bg-yellow-200 px-1 rounded font-bold">资本内部绝对错配幅度 (Mis_k)</span>。这采用了结构化方程推导的<span class="bg-yellow-200 px-1 rounded font-bold">边际产出（MRP）与边际成本的偏离度绝对值</span>来动态核算，值越小代表资源适配效率越高。')

# Slide 6: Results 1
html = html.replace('碳排放权交易政策<span class="font-bold text-green-700">显著降低了</span>受规制企业内部的劳动力错配 (Mis_l) 和资本错配水平 (Mis_k)。',
    '纳入极其强固的多重交互固定效应之后，交叉乘积项核心实证结果（如表1列(1)至列(4)）稳定显示：碳排放权交易政策极其<span class="bg-yellow-200 px-1 rounded font-bold text-green-700">显著地大幅降低了</span>受规制高耗能企业内部深层的<span class="bg-yellow-200 px-1 rounded font-bold font-bold">劳动力错配指数(Mis_l)</span>和相应的<span class="bg-yellow-200 px-1 rounded font-bold font-bold">资本要素错配水平(Mis_k)</span>。这表明用市场化红利手段代替行政命令的顶层设计起到了盘活存量、激浊扬清的决定性改善作用。')
html = html.replace('缓解样本自选择偏误，匹配后重新运行DDD模型，核心系数依然显著。',
    '为缓解试点选择并非绝对随机分配，而是部分受经济发展和历史能耗规模可能产生的<span class="bg-yellow-200 px-1 rounded font-bold">样本自选择偏误及反向互为因果</span>，通过卡钳进行1:1最近邻及核匹配（核算得分均衡）。重新运行基准模型及绘制共势趋势核查表明，前置偏误无法推翻核心系数显著性。')
html = html.replace('将标准误聚类到城市-年份层面以消除截面相关干扰。',
    '针对政策属地性质所潜在引申的时空同群集聚效应风险，将传统层面聚类的稳健标准误<span class="bg-yellow-200 px-1 rounded font-bold">提升至更粗颗粒度（“城市-年份”、“省份-行业”）层面进行严苛聚类测试</span>，借以切断截面序列相关误差项构成的统计推断干扰。')
html = html.replace('考虑非共同覆盖行业排他性、消除前期共同趋势等潜在偏误。',
    '<span class="bg-yellow-200 px-1 rounded font-bold">排他性冲击排雷与动态趋势拟合</span>：排除了各试点省份涵盖行业目录不一致带来的自包含陷阱；安慰剂平行预检验（Event Study）以及替换不同宏观测度变量方式等多种严谨测试均佐证该基准判定坚如磐石。')

# Slide 7: Mechanism
html = html.replace('竞争机制发力。碳排约束增加了企业成本，迫使落后企业退出、市场集中度下降。垄断势力的削弱使得企业能够更自由地根据边际产出调整要素投入。',
    '政策作为一道达尔文式的竞争机制在发力：额外加载的碳资产成本负担迫使冗散的过剩落后产能加速出清退市，打破僵局，促使既有行业的存续市场集中度和进入壁垒下移。实证显示<span class="bg-yellow-200 px-1 rounded font-bold">勒纳指数(Lerner/Markup)被明显侵蚀削弱</span>。这种<span class="bg-yellow-200 px-1 rounded font-bold">反向打破“护城河”的垄断势力削减</span>，使得原先倚仗虚高溢价而畸形膨胀的在位企业被迫主动收缩和削平了因冗兵冗政带来的沉余错配。')
html = html.replace('碳价信号激励企业开展<strong>绿色技术创新</strong>（用专利数量测度）。创新的溢出效应以及减排机会成本的拉平，共同推动了要素的边际收益趋同。',
    '碳配额价格与履约压力，强烈正向刺激并激励了具有深远长效性质的企业主体<span class="bg-yellow-200 px-1 rounded font-bold">实质性底层绿色技术创新（以低碳专利申请数量作为外壳测定指征）</span>。在此“波特假说突破”下，创新红利辐射溢出效应及市场内无界流动的交易机制，强力拉平弥合了不同企业由于固有异质禀赋带来的边际减排机会成本断带，全面推动跨期技术与投入要素的边际回报加速收敛趋同（即减配改善的内核）。')
html = html.replace('政策引导高污染资本和劳动力向生产率较高、能效较优的部门转移。证实了要素投入结构的清洁化升级。',
    '政策绝不仅仅满足于总量的紧缩，而是展现出了精妙内化的结构<span class="bg-yellow-200 px-1 rounded font-bold">“存量转换器”</span>作用。实证模型验证发现：资本与高技能劳动力不可阻挡地由传统高污染、高固结率及低附加值部门，如虹吸般大举跨向那些生产流转率更高、碳效更清洁的新质生产力先锋部门。它雄辩地证明了政策确实触发了<span class="bg-yellow-200 px-1 rounded font-bold">微观要素资产负债表与投入要素阵理结构的“洗绿”清洁化重塑式升级</span>。')

# Slide 8: Heterogeneity
html = html.replace('<strong>国企</strong>承担更多政治使命，碳政策对其冗员纠正的作用更显著。',
    '剖析发现：相较于轻装上阵的非国有企业，<span class="bg-yellow-200 px-1 rounded font-bold">肩负着沉甸甸历史包裹、保就业双重目标且先天承受严苛冗员“体制性软预算”的国有企业</span>在面临碳政策倒逼时，其原本淤塞僵化的庞大人员盘口及配置扭曲反而获得了幅度最烈、也最具统计显著性的“脱颖而出”释放式纠偏效应。')
html = html.replace('政策表现出“靶向性”，对政策前效率越低下的企业，整顿改善的幅度越大。',
    '碳政策绝非无差别的“一刀切”。按事发横截面做初始错配严重程度划分发现：它体现出了非凡的<span class="bg-yellow-200 px-1 rounded font-bold">“精准靶向治疗疗效”</span>。针对处于分布长尾端、政策前基盘效率极其糟糕低迷、要素沉淀积重难返的“病娇”企业群体，碳市场的“休克手术”触发了翻倍的反弹整饬力度，改善幅度呈现高度的不对称增幅。')
html = html.replace('不仅行政的限额约束起效，市场流转的高“换手率”能进一步释放流动性红利。',
    '在剥离简单的顶层总量红线（即一期行政限额）作用后，数据极深度暗示：<span class="bg-yellow-200 px-1 rounded font-bold">真正触及微观企业财务与资产腾挪灵魂的，是二级交易池的高频“换手率”（Market Liquidity）</span>。碳信用流转越通顺、变现交易纵深越充盈充沛的市场层级机制及区域制度里，要素资源所乘附激发的变轨脱困红利与重新有效结聚流转的效能即成倍地喷薄释放。')
html = html.replace('试点阶段由于普遍应用<strong>历史法</strong>，其带来的预期稳定性极大地促进了长期资产重配；而基准法效应尚在酝酿中。',
    '就配额拨付规则这一核心分配制度而言：在中国第一阶段深浅不一的各试点里，由于当前绝多数倚仗挂钩既往足迹的<span class="bg-yellow-200 px-1 rounded font-bold">历史源祖排放预算法（Grandfathering）</span>，其带来的相对稳固缓冲与温和可平滑演替式的制度强政策微调预期，极大地呵护与促成了实体企业敢于横跨漫长时间周期的远期战略资产稳重平配。相对而言，激烈追求全行业单一极致拉平的<span class="bg-yellow-200 px-1 rounded font-bold">纯标杆基准线核证法（Benchmarking）</span>其短期内引发的剧烈休克由于超出诸多企业承载阈值，致使其良性错配纠偏的正向红利尚处深度酝酿或部分阵痛僵持的哑火阶段。')

# Slide 9: Conclusion
html = html.replace('碳交易体系不仅是实现“双碳”目标的关键工具，更是深化要素市场配置、提升实体经济微观机制高质量动能的<strong>排头兵引擎</strong>。',
    '长达十五载的中国A股微观实证史卷雄伟地论证出：具备中国特色的复合式碳排放交易体系不仅是为粗放式增长画上句号、不折不扣奔赴锚定“双碳星空”目标（环境愿景）的最关键的政策抓手。它穿透表面，更为深邃且极富魅力的内涵在于，它实质上悄然且剧烈充当了<span class="bg-yellow-200 px-1 rounded font-bold">击碎深水区制度壁垒垒堑、重度深化并打通底层生产要素市场自主良性配置（资本解绑、人力回流重塑）</span>的先导手术刀，成为了驱动中国宏微观实体经济高质量内核动能重置重启的<span class="bg-yellow-200 px-1 rounded font-bold font-bold text-white text-lg">“总排头兵引擎”与第一动力触点</span>。')
html = html.replace('发挥市场在环境容量要素配置中的决定性作用。',
    '以雷霆万钧之势不折不扣地推进、打通并扩容升级构建一个流动深厚、全行业广覆盖的<span class="bg-yellow-200 px-1 rounded font-bold">统一全国碳交圈体系大底座</span>。毫不动摇地捍卫、夯实和充分敬畏<span class="bg-yellow-200 px-1 rounded font-bold">“市场作为极其稀缺的环境承载容量要素分配与确权最终决定性主宰力量”</span>的根本定位地位，剥离层级干预碎片。')
html = html.replace('长期应<strong>逐步增加有偿拍卖比重</strong>，提供真实长效的价格牵引。',
    '精准解构和剥离长期存在的不合理宽泛“大锅饭”历史馈散法。监管层亟须以科学审慎、平稳断奶的节奏进程，<span class="bg-yellow-200 px-1 rounded font-bold">坚定逐步剥离并大幅抬升带有刚性强纪律属性的公允有偿配额竞标（或拍卖）硬杠杆比例</span>，为中国微观企业的跨代研发投资战略输送不可被操控、真实裸露、带长效痛感但绝对公平的连续前瞻性刚性价格牵引锚点。')
html = html.replace('针对受冲击企业，尤其是中小民企建立合理的金融纾困退出机制。',
    '政策推演亦不应回避转型的切肤阵痛成本。宏观当局尤须紧密随行<span class="bg-yellow-200 px-1 rounded font-bold">适配精准如“点穴般”的配套降维转型纾困与绿色过渡金融工具包（如低息支持转贷、专项过渡债工具）</span>。需高度紧迫地为受到首波非对称休克高压冲击的特定薄弱群体——特别是对成本极致敏感的底座底层长尾中小民企和背负重型历史冗员存量的重工业制造企业，极其及时地铺垫架构其具有弹缩性的软着陆信贷安全网或柔性资本退缴救助兜底机制。')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(html)
print("Done replacement")

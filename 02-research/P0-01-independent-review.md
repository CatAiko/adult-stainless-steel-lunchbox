# P0-01 独立审查（部分完成，未通过阶段门）
日期：2026-12-14 PT。基线 68eb1e530c4ca4d30028a775c1c059c41c2d0a76。已读取 README/AGENTS/charter/status/source-index、Gemini 全文及三张原图；ChatGPT 原始完整报告及引用链未恢复，仅依据项目上下文中的非等容量双层概念（1000+450ml、205×145×95mm）及用户反馈，不能声称完成双方逐条对照。原始成果保留。
## 证据核查（2026-12-14 PT，公开网页；品牌声明非实验）
- E01 FDA https://www.fda.gov/radiation-emitting-products/resources-you-radiation-emitting-products/microwave-ovens ：一般不建议金属容器微波；遵循设备说明。Gemini 所称圆角和无焊点确保100%安全不成立；微波、安全手持须有专门验证，当前禁止宣传。
- E02 Klean https://www.kleankanteen.com/products/34-oz-rise-food-box-meal 34oz/1005ml，品牌限定最高1000W；https://www.kleankanteen.com/products/55-oz-rise-food-box-big-meal 55oz，435.2g，有嵌套和隔板。https://www.kleankanteen.com/products/rise-food-box-family-set 已有嵌套组合。内嵌模块并非市场空白；不能推导销量。加拿大品牌页 https://www.kleankanteen.com/en-ca/products/34-oz-rise-food-box-meal 有用户称自有微波炉均至少1100W、限制影响使用；单一评论非比例。
- E03 Bentgo https://bentgo.com/collections/unique-gifts-for-dad/products/bentgo-microsteel-lunch-box?bvstate=pg%3A5%2Fct%3Ar 品牌声明40oz/1180ml及微波功能；产品专属声明不能外推。
- E04 PlanetBox https://www.planetbox.com/pages/faq Explorer仅可拆托盘可微波，整盒不可以。报告应严格区分。
- E05 Ecozoi https://ecozoi.com/products/ecozoi-stainless-steel-bento-lunch-box-for-kids-and-adults 60oz双层少塑料产品已存在； https://ecozoi.com/collections/leak-proof-lunch-boxes 官网展示41.45美元促销、46.45美元原价，非Amazon价格或支付意愿；独立密封和连接细节待核。
- E06 Data Bridge https://www.databridgemarketresearch.com/reports/global-stainless-steel-lunchbox-market 发布方确有2024全球18.9亿美元、2032预测28.4亿美元、CAGR5.2%说法；非美国Amazon成人子类规模，方法未审计。>1L/在线最快待核。
- E07 QuestionPro https://www.questionpro.com/research/americas-real-eating-habits/ 确有94%居家做饭说法，但不能推导自带午餐比例/结构需求。ezCater 65%、WiseGuy、其余报告评论与价格未核实，保持待证。不得把竞品评论概述当原始VOC。
## 原始成果工程审查
Gemini KOVA：204×146×62mm外包络1846.6ml；假设净深54mm，1200ml要求平均横截面积22222mm²，未扣圆角、坡度、盖侵入等，须CAD容积核算。副盒124×66×47mm外包络384.648ml，320ml目标未必矛盾但须核算；圆杯Ø58×44外包络116.25ml。1200ml空盒与320+60ml嵌套容量不可加总；780ml主餐余量未证实。5mm顶隙不保证防晃，需容差链/提取空间。2.2mm硅胶耐温不等于隔热；报告耐温220°C与>220°C使用表述矛盾/含混。两点锁扣不能证明均匀密封，需盖挠度、压缩率、角部压力和倒置/跌落/热循环测试。490/610g、20k开合、45–55天开模、100%漏水防护、高毛利、洗碗机安全均为假设。护套新增重量、清洁界面和积水风险；微波后食物传热可致烫伤。所谓零塑料接触应精确列出接触材料及合规文件，不能暗示健康优势已经证实。
ChatGPT 双层：上下独立容器提供冷热分离潜力，但层间连接、双盖高度、满载稳定、背包适配、两套密封件、热食使用场景与BOM成本尚未验证；用户偏好非市场证据。尺寸/容量/价格不冻结。原始全文缺失不对未读内容归因。
## 视觉审查
原图1闭合、2平铺、3开盖；三张均2336×1752，Drive原件未更改。灰绿护套、钢盖、圆角、阀舌、宽卡扣视觉语言较一致。平铺显示8个用户级可拆组件（盖总成、圈、主盒、护套、副盒及盖、杯及盖），非工程BOM；开盖图显示两小盒及取下盖，未证明干涉、密封或锁合；闭合图仅可见一侧锁扣及远侧局部，不能证明实际机构。尺寸比例、翻扣转轴、阀门密封、护套固定排水、盖刚度需CAD及样品。保留视觉语言，不保留性能承诺。
## 路线及决策
四组公平候选：A基础单仓+可选独立小杯；B独立双层（含非等容）；C宽浅内嵌；D固定/活动分隔。另考虑独立并排双盒。不以传统非密封叠层代替现代双层，不以传统固定格代替可分离格。各路线先评同样餐型、装填净容量、湿料分离、开合清洗、体积重量、成本；不能微波的路线也纳入。重大安全、合规和目标成本为门槛；不凭主观分值定型。
## P1/P2执行计划（样本目标而非完成数）
P1：采集Amazon US搜索结果、BSR、变体合并、品牌官网，目标30–50去重ASIN，覆盖五类架构及塑料/玻璃替代；记录采集日期、型号、价格/优惠、容量口径、重量/尺寸、评分/评论数、材质、密封和加热限制、原始链接。销量仅以卖家精灵/商机探测器实际导出及估算口径报告；没有即不计算市场份额。区分成人通勤/户外、保温与电加热邻近市场。P2：目标12–20个代表ASIN、200–400条分层评论，按产品、星级、时间、正负向采样，去重变体/重复文本；编码问题、场景、严重度、反例，报告分母、缺失与偏差，不外推总体偏好；先公开可访问数据，若不足再请求实际评论导出。场景任务：装填三明治/饭菜/沙拉、冷热分离、通勤侧放、办公室加热、洗碗机/手洗。机会必须关联原始证据及可证伪条件。P3前不冻结形态；P4做包装尺寸重量、FOB报价、Amazon费率、广告退货及利润敏感性，P5做容积/BOM/密封/开合/热/跌落/清洁验证计划，P6 Gemini母图及一致性审查。
## 协作交换
G01文档已在Drive协作目录创建、写入并回读（正文去尾换行完全匹配、标识ASL-P0-01-G01-R1-20261214）：https://docs.google.com/document/d/1Av9rbhU6fMC1bDSvHG0Duwel1I083x_OxmCPXd_AOeY/edit 。其中明确待验证的来源和任务要求；G01中Klean 329g、ezCater65%、杯不适配23oz等仍需单独核验，不视为本审查已核实。Gemini未被自动调用、未回传；需人工发送链接并回读其独立产出。禁止更改私有权限。阶段门：P0部分完成，继续恢复ChatGPT原始全文、补齐来源及跨模型回传；P1/P2可开展不依赖缺失资料的研究，不进入定型。
# P4-Data-Reset-02｜Gemini 回传独立验收与精筛证据台账

2026-12-17 PT。审计对象：[Gemini独立数据精筛工作集与台账v1](https://docs.google.com/document/d/1t7b9XBlahTWjTS_8yUkCXpJUlK0cmKDnumS5zR8ffr0/edit)，已实际读取全部355段及5表（原文档保留不覆盖；revision AIABs59VfaIH2BM5zLGjyKajhkGI07S9Y-LLOI7ylmdpTTzTC_xmHxnr2TEVFdTPl9sZ3jNcCLtVCGlZLI1E6Es2_kBWw51G4O9OsP-8GT0）。对照 P4-Data-Reset-01、P4-01、P2-Data-01-target-ASIN.csv、实际下载私有Drive [P2原始ZIP](https://drive.google.com/file/d/1ajqmQGkjEaCOP5UZhn1a6hgz_22fSthL/view)。ZIP 476318字节、SHA256 659597d137ae132eab1b525e223592363daaa9cd26cb7aaec91c10eb60f9cde4，与原始记录一致；6文件CRC通过，合并表2994条。

## 结论
- **修正后有条件验收通过，进入轻量主动工作集。** Gemini对38条初筛逐条记录、主动查找结构反证、提出样品与成本缺口，方向符合任务；但统计计数、场景分层及部分用语不能直接接纳。新工作集不以Gemini数字和证据等级直接为准。
- 38/38初筛ID完全一致。补缺台账11行实际13个唯一ID（2行各2个），证据卡另有 R1NJQA6VD0OYZC、R2FNTWK3MDKJMR 未入补缺表；竞品审计另引用R3UL0OC1VNGM77。合并文档全部表格引用共54个不同ID（38原索引+16新增引用）。按原CSV review_id连接，54/54命中，已逐条阅读英文标题及正文；未访问Amazon现场核验真实性，不宣称独立消费者54人。A卡实际引用30个ID，B卡14个，交集1（R1TXZF06XFR1TM），并集43，显然不能当报告的22/15独立计数。分类表部分单元格文本提取为空，按正文及原文独立判断，不猜测不可见标签。
- ChatGPT复审后A=23（真实成人场景且具体、包含两条固定格反向体验及一条隔板失败，三条Verified字段空白明确标限）、B=19（材料/安全/产品对照、工作场景未明或非目标边界）、C=12（无增量、非目标类目或变体污染归档），总54；其中初筛38=>23A+4B+11C；新增16=>15B+1C。没有证据表明低信息评论为伪造，无D强判。不同主题可引用同一评论，不增加独立样本数。并非对剩余2940条逐条判定无效；原包、已用历史分母与方法保留。
- 关键纠错：R398YDIHMLWOBX明示本人工作餐，即使商品面向混龄也不能判为儿童使用，仅因冗余/Verified空归C；R7KV4C956F99I在Gemini正文A卡却台账排除，本次统一C。ROPI38ENRCREL、R3PFSAHGXKRH88、R1AOPOL3UFGEV2未明确成人真实办公场景，作为功能/材料对照B，不当成人购买偏好。R1HRIXAMDTW4MH及R1NJQA6VD0OYZC为校餐反证；R1FH1TELMIACPC为玻璃控制。R3VASAYFSU4PQH只抱怨描述无退货明确说法，R2FNTWK3MDKJMR确有退货意图；不能从POE均价称其付了58美元。R1BGJ5CVQBMRUJ未说沙拉；R2AYGQHJJSP8ZL未报告谨慎平放通勤实验；RJGJS0LBSMEF未证实热食负压，仅报告冷热均难开；R1TXZF06XFR1TM所谓表面刮落未证明涂层机制。评论所述事故/安全性能均需专业验证，不能视为实验室实证，也不直接推出所有涂层禁用、必须泄压阀或必须去除木竹部件。
- 竞品：9款源线索的历史SS/POE价格均能对照旧目标表；将34–39区间和高端POE均价分开，不写现售价。将Modaniam 42oz降级，Bestfull低价家族纳入简洁基准；拟7个核心竞品角色，其余为明确问题按需调用（不因同品牌删除有价值评论）。Klean Kanteen Rise未核实Amazon实际型号/来源价格及重量，本次只保留候选，避免新增数据膨胀。Black+Blum 2×500ml、Modaniam等独立密封及实际变体仍待实物/官方说明验证。原始P1全量无需再次加载或新采。
- 不改变RC首发研究假设、RB挑战、RA对照，不推进制造或冻结规格。价格、选型、容量、用户偏好率仍无充分直接证据；下轮以样品、具体场景与商业决策为主。

## 54条证据复核索引
A=当前成人实际场景；B=特定技术/对照/边界，按需；C=不进活跃上下文。源数据行指 P2_Reviews_All_Deduped_UTF8.csv 的数据记录序号（表头后第1条，即CSV逻辑记录而非文本行）；采购变体为源表review_url_asin链接线索而非订单确认，采集ASIN≠购买ASIN。Verified Y表示导出标注，空未知，不据此决定评论真伪。全部原文保留在私有原档，本台账仅保留定位和审核意译。
| 级 | review_id | 数据行 | 采集ASIN | review_url_asin | 星 | Verified | 复核结论 |
|---|---|---:|---|---|---:|---|---|
| A | R1BGJ5CVQBMRUJ | 193 | B0DP9N87TP | B0DP9N87TP | 5 | Y | 47oz配偶午餐、背包不漏、轻巧易洗去塑；无明确沙拉 |
| A | R2W7K15VL0DDA7 | 194 | B0DP9N87TP | B0FL1S562J | 4 | Y | 27oz固定分格，工作车辆携带，部分食物放不下；非47oz活动隔板 |
| B | RJGJS0LBSMEF | 267 | B086VGB1LN | B07SR49JCG | 1 | Y | 47oz难开启10分钟、隔片移动；冷热均可能锁紧自述，不能断定热食负压或阀必需 |
| C | R7KV4C956F99I | 273 | B086VGB1LN | B07XY7ZRMH | 5 | Y | 27oz工作带餐轻便/冰箱，真实但增量较低；不同时计核心卡 |
| A | R4Y0G2OV2HJ4C | 283 | B086VGB1LN | B07SR49JCG | 5 | Y | 47oz大沙拉工作餐，轻体/防漏自述 |
| A | RFUP034YCX3IY | 374 | B086VGB1LN | B086VGB1LN | 2 | 空 | 40oz工作包隔片滑移、整盒不漏自述；Verified空 |
| C | ROUFDTB6TP0KO | 573 | B0FT3B6GWP | B0FT3B6GWP | 5 | Y | 泛赞配偶份量大，无增量 |
| A | R3C9X90GLS13XE | 574 | B0FT3B6GWP | B0FT3B6GWP | 4 | Y | 工作实际小烤箱复热、防漏自述；不迁移加热能力 |
| A | RTSTKMKGFD3W6 | 576 | B0FT3B6GWP | B0FT33RWMS | 5 | Y | 工作与家庭同用2×28oz、喜简单无标识、无分隔/易拆洗 |
| A | R2AYGQHJJSP8ZL | 577 | B0FT3B6GWP | B0FT3B6GWP | 5 | Y | 40oz摩擦隔片和硅胶圈易拆洗，轻量；没有平放试验 |
| A | R30JJD8U25G3ID | 579 | B0FT3B6GWP | B0FT36YS8R | 5 | Y | 28oz配偶餐、隔片较低、易洗易开、手袋携带；非女性通用餐量 |
| B | R1KMKZLB64AXUZ | 584 | B096WC6V2Z | B096WKYTT2 | 2 | Y | 碳黑机洗约2个月喷漆脱落，办公室/食物污染担忧；非实测材料合规 |
| C | R2YB1538FFD7ML | 595 | B096WC6V2Z | B096WC6V2Z | 5 | Y | 配偶喜欢的短评，低信息而非已证虚假 |
| C | R34EZ7P0D4KPXS | 607 | B096WC6V2Z | B096WB9384 | 5 | Y | 工作/自驾泛赞无漏，现有更详记录；可按需回查 |
| B | RAH1LVMEXKRAB | 612 | B096WC6V2Z | B096WC6V2Z | 1 | Y | 儿童餐盒加热时打火烧损的用户自述，仅危险机制反证 |
| A | R319TORPIEQVGG | 619 | B096WC6V2Z | B096WC6V2Z | 5 | Y | 工作减塑、玻璃重；复热不同、难开、自述无漏、油污易洗；无安全实测 |
| B | R2RPGFPKK60AMM | 695 | B096WC6V2Z | B096WC3J6N | 2 | Y | 浅蓝变体按其所述机洗1次涂层剥落；仅针对该变体 |
| B | ROPI38ENRCREL | 844 | B0H2CHMHKP | B0H2CHMHKP | 4 | Y | 主+两杯套装有份量/价值/清洗优点，隔片机洗锈；仅泛称工作复热条件 |
| B | R1OB58LHVKEH0G | 846 | B0H2CHMHKP | B0H2CHMHKP | 1 | Y | 小容器折边未良好处理清洗割伤；工艺安全复核 |
| B | R3PFSAHGXKRH88 | 864 | B0H2CHMHKP | B0H2CHMHKP | 5 | Y | 主+杯套装组织能力/收纳，泛用场景；正文6.6oz与变体9oz不一致 |
| B | R2UQK5E0V63WRH | 905 | B0H2CHMHKP | B0H2CC51ZC | 1 | Y | 27oz+两杯首次水煮蛋潮气渗漏，纯硅胶盖待实物核实 |
| C | R3UL0OC1VNGM77 | 952 | B0G4PND9J8 | B0G4PKGGZJ | 2 | Y | 3罐旅行罐变体，不能将重/螺纹粗糙归给42oz盒；仅归档变体审计 |
| B | R33BYKCWX5AI7O | 963 | B0G4PND9J8 | B0G4PND9J8 | 1 | Y | 农忙配偶期待长时热食，非目标保温预期反证；未明确12点 |
| C | R27K43BX9UJFOQ | 986 | B0G4PND9J8 | B0G4PND9J8 | 5 | Y | 配偶成人42oz适用/不漏，拟给儿童买，真实但与更具体证据冗余 |
| C | R7MZE38L8ZUDX | 1070 | B0716B2ZFK | B0716B2ZFK | 5 | Y | 退休父亲带餐的情感/礼品线索，不解决当前结构决策 |
| B | RTC8QAVHX4LM4 | 1077 | B0716B2ZFK | B0716B2ZFK | 5 | Y | 复买、手工具调扣，非明确工作实际成人场景；不能推主流容忍 |
| A | RJLVNU19K1CZV | 1118 | B0716B2ZFK | B0716B2ZFK | 5 | Y | GreenLunch工作餐三明治+水果+坚果 |
| A | RIAJVKXXKSO54 | 1125 | B0716B2ZFK | B0716B2ZFK | 1 | Y | 每天工作带餐一月扣断 |
| A | R2MK28XFNFXFT6 | 1127 | B0716B2ZFK | B0716B2ZFK | 5 | Y | 丈夫每日工作餐，指纹、干食/鹰嘴豆泥/带汁水果，不愿放液体 |
| A | R2AYKEN48X6MDM | 1158 | B0716B2ZFK | B0716B2ZFK | 2 | Y | 工作厚三明治压扁，锁扣松、液体不放心 |
| C | R1N6OF2XL7HJ5C | 1651 | B0D1C2FHH4 | B0D72NW814 | 5 | Y | 配偶3层泛赞，缺具体使用，归档 |
| A | R1GYEK7C1SWPS4 | 1657 | B0D1C2FHH4 | B0D1C2FHH4 | 5 | Y | 同共享家族2层，短/长工作日按需减件 |
| A | R1W9ORCXJ8RM1H | 1661 | B0D1C2FHH4 | B0D72NW814 | 5 | Y | 同家族3层灵活及酱碗，办公同事提及，微波宣称冲突 |
| A | R3QTVB8JVTM331 | 1684 | B0D1C2FHH4 | B0D72NW814 | 3 | Y | 同家族3层，遗失顶盖无法闭合，无办公室微波后弃置 |
| A | RJLSBI6SMXCOC | 1698 | B0D1C2FHH4 | B0D72NW814 | 5 | Y | 同家族3层夏季冷食、办公使用及蘸料 |
| A | R1TXZF06XFR1TM | 1794 | B09N6MPH71 | B0762TFXKS | 1 | Y | Ecozoi对应三层变体：串味、层间/格间液体限制、扣件与表面刮落自述；未证实涂层机制 |
| B | R3VASAYFSU4PQH | 1797 | B09FY7SFHF | B09FY7SFHF | 1 | Y | 标签与页面加热宣称冲突，抱怨价高；未明确退货 |
| B | R1AOPOL3UFGEV2 | 1800 | B09FY7SFHF | B09FY7SFHF | 5 | Y | 比较Monbento等产品易洗、无味、耐用、价值；未明确成人工作场景 |
| B | R2J0DSV03ETTLG | 1801 | B09FY7SFHF | B09FY7SFHF | 4 | Y | 木板拼接做工及胶圈闭合需复查；不等于所有木竹不合格 |
| B | R2FNTWK3MDKJMR | 1802 | B09FY7SFHF | B09FY7SFHF | 2 | Y | 自述标签冲突并拟退货；此前卡内引用未入补缺台账 |
| A | RU2PLP3NAODAS | 1809 | B0BYPFQJ85 | B0BYPFQJ85 | 2 | Y | 900ml使用者复热不均且不适合工作复热，认可密封按钮；用户自述非物理实验 |
| A | RBUC8633CPB | 1815 | B0BYPFQJ85 | B0BYPFNCJH | 5 | Y | 配偶所用1.2L大沙拉；未用微波 |
| A | R2YWDZGIYJADYN | 1830 | B0BYPFQJ85 | B0BYPF3LPZ | 5 | Y | 950ml碗日常工作餐，复热认可，底凹痕仍接受 |
| A | R3FA43C5UPCX31 | 2166 | B0GXZ5QS9Z | B0GXZFC2D9 | 5 | 空 | 32oz四格工作餐、沙拉/蘸料/饼干，转移至餐盘复热；Verified空 |
| A | R3PBWGLX2A8ALE | 2198 | B0GXZ5QS9Z | B0GXZ5QS9Z | 3 | 空 | 成人主餐空间不足，盖内凸且扣难对齐；Verified空 |
| B | R1X3FOPR4RCOBF | 2209 | B0H87N3ZVG | B0H87N3ZVG | 3 | Y | 双盒套装缺束带/希望更厚；配置与品控反证 |
| C | R3601VA6MK47RZ | 2382 | B09KTLWGXH | B09KLDQKP8 | 4 | Y | 工作带餐泛赞，不提供差异信息 |
| C | R2E2AGLC74M39C | 2428 | B0BWM11CZB | B0BWLSFQPB | 4 | Y | 带蒸汽孔保温提锅相邻品类，排除主集 |
| C | R3VOR9K2C700F0 | 2430 | B0BWM11CZB | B0BWM11CZB | 5 | Y | 保温提锅用途及餐型，不混入单壁钢盒 |
| C | R398YDIHMLWOBX | 2465 | B0GY62ZK4H | B0GY21B7QV | 5 | 空 | 明确本人工作餐，不能因商品混龄说是儿童；Verified空且增量低归档 |
| B | R1FH1TELMIACPC | 2693 | B07177LV2V | B072PVSXS1 | 3 | Y | 玻璃控制组密封圈霉/无替件，不计钢盒成人偏好 |
| B | R1HRIXAMDTW4MH | 2968 | B0BDB6PNV8 | B0BDB6PNV8 | 5 | Y | 明确儿童校餐44oz湿食跨格渗漏；仅技术对照 |
| B | R1NJQA6VD0OYZC | 2969 | B0BDB6PNV8 | B0BD96T9DY | 1 | Y | 44oz学校午餐串汁、薄/锈/味反证；此前卡内引用未入补缺台账 |
| B | R3PJHMIXLL1CHT | 2985 | B0BDB6PNV8 | B0BD9C21GP | 1 | Y | 44oz变体胶圈反复脱落漏液、加热危险自述 |

## 使用方式
默认只读取 [P4精简研发基线v1.0](P4-Data-Reset-02-active.md)。此文件供按ID查证，不默认导入新会话；原始评论源仍留原包。G03如已实际回传则先独立验收其证据对齐，不重复生图；未回传时以轻量基线继续。

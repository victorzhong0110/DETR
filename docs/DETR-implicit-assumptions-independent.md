# DETR 主流检测方法共同依赖的隐含假设：独立提取（第 2 轮）

2026-12-28 · 底本：本地 Zotero 集合「DETR 文献 176 篇（全文 · 2026-12-28）」的 176 篇 PDF 提取全文（10,119,207 字符 / 2,658 页）。

**范围**：以有监督二维框检测为中心，覆盖 DETR 系、YOLO/FCOS 系、航拍小目标、动态分辨率/级联放大、特征融合、蒸馏与预训练、校准与评测相关论文。文中的「假设」是分析者从方法的默认选择中反推出来的表述，不是作者原话；每条都给出库内原文证据、边界反例和一条可执行的判据。

**方法**

- 先做全库前提语句扫描：`assume/assumption` 只出现在 45 篇（90 处），`hypothes*/premise` 32 篇（56 处），`popular belief/common practice/conventional wisdom` 31 篇（40 处）。论文极少把前提写进假设段，所以改用「从设计默认反推」：沿检测流水线的每个决策点（输入分辨率 → 局部计算 → 特征层 → 融合权重 → token/query 选择 → 匹配 → 监督 → 预训练/蒸馏 → 推理排序 → 评测协议 → 归因）问同一句话——**这类方法要成立，必须先默认什么？**
- 每条假设必须同时满足：① 多篇主流方法依赖；② 库内至少两处原文支撑；③ 库内至少一处边界或反例；④ 给出事前可判定的检验。
- 与上一轮（PR #2）的关系：上一轮定向抽读 36 篇（31 份仓库 PDF + 公开版），以匹配/查询/证据链为纲；本轮从 176 篇全文出发，按「观测—分辨率—特征—监督—评测」的流水线抽取 12 条。重合主题（匹配、标注、置信度、归因）按独立证据重写；本轮新增的覆盖范围包括：单一输入分辨率、按需放大、训练-测试分辨率一致性、浅层细节的净收益、可学融合权重、token/位置重要性估计、NMS 与评测截断、跨设置可比性。

---

## 一页总览

| # | 层次 | 隐含假设（一句话） | 主要依赖者 | 最易失效的情形 |
|---|---|---|---|---|
| 1 | 观测 | 一张图用一个全局输入分辨率就足以承载所有目标的判别信息 | 固定分辨率检测器、FPN 系（R13、R17、R20、S20、R31） | 目标极小、类别细粒度、图像远大于可训练分辨率 |
| 2 | 观测 | 把计算集中到「有希望」的局部区域，边际收益为正，且区域可由当前低代价线索估出 | 动态放大/级联/稀疏查询（R25–R34、R36、R41、R54、R56） | 选区线索不可靠；匹配高分辨率基线后收益消失 |
| 3 | 观测 | 训练与推理时目标所见的像素尺寸分布一致，或偏移不影响比较 | 所有固定分辨率训练 + 评测、迁移评测（R16、R14、R32、R35） | 训练/测试分辨率错配、test-time 放大未重训 |
| 4 | 表征 | 浅层高分辨率细节是净收益：渠道打开后只会补信息 | FPN/多尺度解码器/高分辨率复活（R13、N74、N16、R21、R22） | 噪声/背景被引入；瓶颈是类别混淆而非定位 |
| 5 | 表征 | 尺度变化的统一解是「可学的特征融合」，且同一融合规则能跨图像泛化 | ASFF、RT-DETR CCFF、DAMoE、ReDHF-CSDF（R15、R20、N18、N16） | 固定融合已够用；增益来自算力重分配而非权重 |
| 6 | 表征 | token/候选位置的重要性可由当前层响应（置信度、注意力、分类分）低成本估出 | Sparse DETR、Focus-DETR、QueryDet、DynamicViT、动态 query 系（R23、N65、R31、S28、R24、R52、N01） | 选择器相关性弱；固定 Top-K 即可复现总 AP |
| 7 | 监督 | 一对一二分匹配的「最优对应」就是最好的学习信号 | 全部 DETR 系检测器（R17、R18、S02、S03、S04、R20、S09） | 匹配歧义/跨层不稳定/正样本稀疏导致优化目标冲突 |
| 8 | 监督 | 单标注框 + 类别标签足以定义目标；漏标与歧义可忽略；mAP 反映可用性 | COCO 协议与全部有监督方法（S10、R17、R23 协议、R43、N23、R44） | 标注者分歧、框大小偏差、AP50/AP75 方向相反 |
| 9 | 监督 | 额外监督、预训练、蒸馏的知识可迁移到主分支，辅助代价可在推理期无损移除 | H/Co/Group-DETR、Mr.DETR、RT-DETRv3、DEIM、Le-DETR、Plain DETR、D-FINE、RT-DETRv4（S05–S07、N36、N42、N43、N13、N67、S09、N44、N45） | 辅助分支与主分支冲突；教师/损失/对齐位置不匹配；教师本身有错 |
| 10 | 推理 | 置信度分数在同类别内跨图像可比，且高分候选的边际价值更高 | 置信度阈值/NMS、Top-K query 选择、级联延迟规则、校准（S29、R44、N21、N23、R41、N70、R53） | 框尺寸/遮挡/域变化改变分数含义；分数与定位质量错位 |
| 11 | 评测 | NMS、最大检出数、AP 阈值与数据划分只是细节，不改变方法排序 | 实时检测对比、基准论文、所有报 AP 的工作（R20、S20、N35、R37、R43、N78、R35、R36） | 无 NMS 与有 NMS 对比不公平；maxDets 截断；AP50 与 AP 方向相反 |
| 12 | 归因 | 单模块消融中的 AP 变化可归因于该模块声称的机制，且不同设置的 AP 可直接比较 | 几乎所有 DETR 变体的消融与跨论文排名（R23、N65、N51、R53、R35、R37、N44、R44、N74/N67） | 隐藏变量（分辨率、类别粒度、预训练、架构）承担了增益 |

---

## A. 观测与分辨率（假设 1–3）

### 1｜一张图用一个全局输入分辨率就足以承载所有目标的判别信息

**谁在默认它**：几乎所有固定输入分辨率的有监督检测器。DETR（R17）用短边 800 的单一输入；RT-DETR（R20）与 YOLO 系（S20）在 640 附近训练与评测；FPN（R13）明确以「single input image scale」构建金字塔。多尺度是**网络内部**的特征层，不是**观测端**的分辨率。

**原文证据**

- R13（item 28）FPN：「The result is a feature pyramid that has rich semantics at all levels and is built quickly from a single input image scale.」——多尺度特征金字塔本身就是「单输入分辨率够用」的产物。
- R31（item 45）QueryDet：「The most common and effective way to promote small object detection is to use high-resolution images or feature maps. However, both approaches induce costly computation since the computational cost grows squarely as the size of images and features increases.」
- 人类视知觉的参照：R03（item 18）指出 32×32 缩略图足以判断场景语义类别，观察者能以 80% 正确率报告场景中 4–5 个物体；但 R02（item 17）标题即「Object Categorization in Finer Levels Relies More on Higher Spatial Frequencies and Takes Longer」，R01（item 16）显示客体类别越细（subordinate 层级），缺失高频的伤害越大。**所需分辨率取决于判别粒度**，不是固定常数。
- R35（item 49）把分辨率设为显式变量后：「much of the benefit attributed to slicing is a resolution effect: on VisDrone, a single pass trained at a higher resolution outperforms tiling with box fusion ... for every detector that could be trained at that resolution, and at equal compute a higher resolution helps more than a larger model.」

**边界 / 反例**

- R37（item 51）TT100K：同 YOLO26n 加 P2 高分辨率头，45 类 mAP@0.5 从 73.1→72.7；把 45 类并为 3 个粗类则 89.7%——瓶颈是细粒度类间混淆，而不是分辨率。
- R06（item 21）DRNet：「the predictor learns the smallest resolution that can retain and even exceed the original recognition accuracy for each image」；R08（item 23）AdaScale：「re-scaling the image to a lower resolution will sometimes produce better accuracy」（+1.3/+2.7 mAP，1.6×/1.8× 加速）——分辨率不是单调越高越好。
- R35：单次 2048 在 VisDrone 上胜 1280+切片 2.8–3.5 AP(val)；但在 DOTA（图像远超可训练分辨率）切片+SCAHI 胜单次 2048 4.3–5.6 mAP50。

**如何推翻**

固定 detector 与训练预算，跑 训练分辨率 × 测试分辨率 的网格（如 640/1280/2048），并按目标尺寸分桶报 AP、AP@0.5、AP@0.5:0.95 与延迟。若同一模型在匹配像素/算力预算下，提高测试分辨率不再带来收益，或收益完全由更大的模型/更长的训练复现，则「固定单分辨率足够」在对应区间成立；反之给出它失效的边界。

---

### 2｜把计算集中到「有希望」的局部区域，边际收益为正且区域可由低代价线索估出

**谁在默认它**：动态放大、级联、强化学习选区、稀疏查询、foveation 与 VLM zoom。代表：R25（Dynamic Zoom-in）、R26（AutoFocus）、R27（RL 大图检测）、R28（Selective region enlargement）、R29（AdaZoom）、R30（FOVEA）、R31（QueryDet）、R33（Cascaded Zoom-in）、R34（MRU-YOLO）、R36（GRAIN）、R41（confidence cascade deferral）、R54（VLM zoom）、R56（ZoomDet）。

**原文证据**

- R31（item 45）QueryDet：「it first predicts the coarse locations of small objects on low-resolution features and then computes the accurate detection results using high-resolution features」；COCO 上 mAP +1.0、mAP-small +2.0、高分辨推理 3.0× 加速；VisDrone 2.3× 加速。
- R29（item 43）AdaZoom：VisDrone2019 上 AP +4.64%。
- R34（item 48）MRU-YOLO：相对 YOLO11n-640，SeaDronesSee ODv2 +2.32、VisDrone2019-DET +3.28 个百分点（三次独立运行）。
- R56（item 70）ZoomDet：SeaDronesSee 上用 Faster R-CNN 获得 >8.4 绝对 mAP 增益，只增加约 3 ms 延迟。
- R30（item 44）FOVEA：「take inspiration from biological vision systems that allocate more foveal 'pixels' to...」——用仿生论证把「把像素集中给重要区域」当成无争议的收益。
- R41（item 55）是少见的条件化分析：「Despite being oblivious to the structure of the cascade — e.g., not modelling the errors of downstream models — such confidence-based deferral often works remarkably well in practice.」作者指出它在三种情况下会被后验延迟机制显著改进：(i) 下游模型只擅长一部分输入；(ii) 标签有噪声；(iii) 训练/测试分布偏移。

**边界 / 反例**

- R35（item 49）：在匹配分辨率（VisDrone 2048）后，单次前向胜 1280+切片+box fusion 2.8–3.5 AP(val)；「standard SAHI is the weakest configuration」。切片有独立价值的是 DOTA 这类图像尺寸远超可训练分辨率的场景。
- R37（item 51）：粗到细级联在 TT100K 上 45 类 89.5% mAP@0.5（+16.4 点），但收益来自类别粒度（粗类 89.7% 已接近），不是「更多像素」。
- R53（item 67）BUTR：动态 query 的作用被论证为「budgeting」——分配 query 容量，主要覆盖少见的稠密长尾，被总 AP 稀释。
- R36（item 50）GRAIN：在 call-matched 预算下比较「选区」才有意义，固定 2×2 tile 会在不同图像上浪费预算。

**如何推翻**

在**相同像素/时延预算**下比较 {按置信度选区, 按密度选区, 均匀探索, 全图单次}；用全切片 SAHI 作为离线参照（注意它也有边缘截断与误检），统计「整图漏检但局部能检出」的实例被选区覆盖的比例，并分「整图完全无响应」与「有响应但低分」两类。若选区覆盖率低，或匹配分辨率后收益消失，则该假设在对应设置下不成立。

---

### 3｜训练与推理时目标所见的像素尺寸分布一致（或偏移不影响比较）

**谁在默认它**：所有在固定分辨率、固定数据划分上训练并直接评测的检测器；以及「在 COCO 上训练、在航拍小目标上测试」一类迁移评测。

**原文证据**

- R16（item 31）Fixing the train-test resolution discrepancy：「existing augmentations induce a significant discrepancy between the size of the objects seen by the classifier at train and test time: in fact, a lower train resolution improves the classification at test time!」并提出在测试分辨率上做便宜微调；标题本身就是对这条假设的反驳。
- R14（item 29）SNIP：「Contrary to the popular belief that deep neural networks can learn to cope with large variations in scale given enough training data, we show that SNIP offers significant improvements (3.5%)」。
- R35（item 49）：「sliced inference such as SAHI is the standard remedy for small objects in high-resolution imagery, but its gains are usually measured against low-resolution baselines」——许多「切片有效」的结论其实依赖训练-推理的尺寸错配。
- R32（item 46）SAHI：切片 + SF 微调后累计 +12.7% / 13.4% / 14.5% AP（FCOS / VFNet / TOOD），说明测试期切片后还需在对应分辨率上微调。
- R55（item 69）多尺度对齐蒸馏：「we first identify the challenge of applying knowledge distillation (KD) to teacher and student networks that act on different input resolutions」。

**边界 / 反例**

- R08（item 23）：测试时缩小输入反而提高 mAP（1.3 / 2.7 点，1.6×/1.8× 加速）——「匹配」不是单向的「越大越好」。
- R06（item 21）：每张图的最优分辨率不同，用先验单一分辨率必然有损。
- R44（item 58）：测试分布一变，条件校准的可迁移性就失效（见假设 10）。

**如何推翻**

同一 detector，训练分辨率 ∈ {640, 1280, 2048} × 测试分辨率 ∈ {640, 1280, 2048}，固定其余变量，按目标尺寸分桶报告 AP 与 AP50；若「测试分辨率提升」的收益在训练分辨率也匹配时消失（或反转），则结论依赖 train-test 错配；若跨行方向稳定，则假设成立。

---

## B. 表征、融合与选择（假设 4–6）

### 4｜浅层高分辨率细节是净收益：渠道打开后只会补信息

**谁在默认它**：FPN 与多尺度融合（R13、R18、S04、R20）、多尺度 DETR（R22 TS-DETR、N74 Mask DINO）、高分辨率特征复活（N16 ReDHF）、小目标 DETR 改进（R21、N15、R51）。R21 的措辞很典型：「RT-DETR utilises a Transformer that receives input solely from the final layer of Backbone features ... ignores detailed information such as edges, texture or colour gradients that are critical to the location of small objects at lower levels」。

**原文证据**

- R13（item 28）FPN：「combines low-resolution, semantically strong features with high-resolution, semantically weak features via a top-down pathway and lateral connections」，得到「a feature pyramid that has rich semantics at all levels」。
- N74（item 328）Mask DINO Table 10（COCO 50 epoch，box/mask AP）：single scale(1/8) 45.8/45.1；3 scales 50.5/45.8；4 scales 50.5/46.0。原句：「using more feature scales in the decoder consistently improves the performance」。
- N16（item 212）ReDHF：「the highest-resolution feature preserves rich local details for tiny objects, DETR-like detectors often discard it due to its large computational cost, while directly reintroducing this feature also brings dense background noise.」复活后最佳变体 +1.4 AP（AI-TOD-v2）、+1.6 AP（VisDrone）、+1.5 AP（SODA-D），tiny/small 增益最明显。
- N67（item 314）Plain DETR：单尺度解码器可匹配多尺度——Table 5a/b 多尺度 49.6（无 MIM）/51.1（有 MIM），单尺度 P3 49.7/50.9；原句「Multi-scale feature maps for the decoder can be removed. ... using high-resolution feature maps can match or even surpass the performance of using multi-scale feature maps.」BoxRPB 相对 37.2 AP 的 plain baseline +8.9 mAP；MIM「proves crucial for remedying dependencies on the multi-scale feature maps」。

**边界 / 反例**

- R37（item 51）TT100K Table 2：同 YOLO26n 加 P2，45 类 mAP@0.5 73.15±0.60 → 72.73±0.99（**下降**），但 mAP@0.5:0.95 54.30±0.52 → 55.04±0.46（**上升**）；3 粗类 88.72±0.26 → 89.66±0.08。高分辨率头补定位、不解决细粒度类别混淆。
- N16 自己承认直接引入最高分辨率特征会带来「dense background noise」，需要 CSDF/EGSS 等抑制设计——「渠道打开」不等于净收益。
- R35（item 49）：当把分辨率作为显式变量，很多「切片/细节」增益其实是分辨率效应。
- N67：在层次化 backbone（Swin）+ 全局注意力 + BoxRPB + MIM 的组合下，多尺度解码器并非必需。

**如何推翻**

同一 detector、同一训练预算做 2×2×2 因子：{P2/P3 浅层注入 开/关} × {类别粒度 细/粗} × {目标尺寸 小/中/大}，同时报 mAP@0.5、mAP@0.5:0.95 与分桶 AP。若加入浅层特征只在定位指标上升、在分类/严格 IoU 指标不升或下降，或只在某一类别粒度下有效，则「浅层细节是净收益」不成立（至少不普适）。

---

### 5｜尺度变化的统一解是「可学的特征融合」，且同一融合规则能跨图像泛化

**谁在默认它**：FPN 之后的几乎所有 neck/encoder：ASFF（R15）、RT-DETR 的 CCFF（R20）、双向/跨尺度融合、DAMoE-DETR（N18）、TS-DETR（R22）、ReDHF 的 CSDF（N16）、Adaptive DETR（R51）、PaQ-DETR（N01）等。这是仓库 `AGENTS.md` 第 7 条「动态权重优于固定融合」所对应的领域默认。

**原文证据**

- R15（item 30）ASFF：「Pyramidal feature representation is the common practice to address the challenge of scale variation in object detection. However, the inconsistency across different feature scales is a primary limitation ... adaptively spatial feature fusion (ASFF). It learns the way to spatially filter conflictive information to suppress the inconsistency, thus improving the scale-invariance of features, and introduces nearly free inference overhead.」
- N18（item 216）DAMoE-DETR：「Existing density-guided detectors mainly use density to reweight or select features or to adapt object queries, while retaining largely shared feature transformations across spatial locations. We therefore recast density from an importance cue into a routing signal that determines which feature transformation is applied at each location」——说明主流默认「位置共享的融合/变换」；他们要改成按密度路由。
- N16（item 212）ReDHF 的 CSDF：「first constructs a semantically enhanced highest-resolution feature and injects its fine-grained details into the shallow feature under a moderate cost」——用可设计/可学习的融合把「高分辨率细节」安全接入。
- R51（item 65）Adaptive DETR：dynamic sampling points + feature-guided adaptive attention updates（把「采样点与注意力权重应随输入变化」写进标题）。
- N01（item 182）PaQ-DETR：针对「fixed learnable queries」的 query utilization imbalance，用共享隐模式 + 内容条件加权的 image-specific queries。

**边界 / 反例**

- N67（item 314）Plain DETR：在合适 backbone/预训练/位置偏置下，不需要多尺度融合也能达到同级水平（63.9 mAP，Swin-L + O365）。
- R37（item 51）：类别粒度混淆主导时，融合层次/分辨率的改动都不解决。
- 库内**没有**同等数据、训练、调参预算下「固定融合 vs 动态权重」的受控比较：ASFF 等只报告「自适应有效」的正面结果；BUTR（R53）则把「动态」拆成「预算」而不是「权重」。可用的间接警示是 R53：若动态增益主要来自给每个区域/样本分配更多 query/算力，那么把它归因给「权重自适应」就过早。

**如何推翻**

按仓库 ledger 流程做四臂 factorial：{原版, 固定融合, 共享标量权重, 输入条件动态权重}，等数据、等训练/调参预算、≥3 种子；事前声明判据（例如动态权重需在同预算下 ≥ 固定融合 +0.5 AP 且延迟增加 ≤10% 才算「优于」）。若动态臂不能稳定超过固定臂，或收益可被「等算力下只增加融合通道/参数量」复现，则假设在对应区间不成立。**允许该项被否定**（`AGENTS.md` 第 7 条）。

---

### 6｜token/候选位置的重要性，可由当前层响应（置信度、注意力、分类分）低成本估出

**谁在默认它**：编码器 token 稀疏化（R23 Sparse DETR、N65 Focus-DETR、S28 DynamicViT）、稀疏查询（R31 QueryDet）、两阶段 query 选择（N52 Salience DETR 所批评的主流）、动态 query（R24 DQ-DETR、R52 DG-DETR、N46 CrowdQuery、N01 PaQ-DETR）、动态预算（R53 BUTR）、query 间关系（N02 Dual-R-DETR）。

**原文证据**

- S28（item 416）DynamicViT：「We observe the final prediction in vision transformers is only based on a subset of most informative tokens ... we devise a lightweight prediction module to estimate the importance score of each token given the current features.」
- R23（item 37）Sparse DETR：「the detection performance hardly deteriorates even if only a part of the encoder token is updated」；「achieves better performance than Deformable DETR even with only 10% encoder tokens on the COCO dataset」；总计算 -38%，FPS +42%。
- R31（item 45）QueryDet：在低分辨率特征上预测小目标粗略位置，再只在高分辨率特征上计算这些位置。
- N52（item 284）Salience DETR：「mainstream two-stage frameworks of them perform dense self-attention and select a fraction of queries for sparse cross-attention ... introduces a heavy computational burden and high dependence on stable query selection. This paper demonstrates that suboptimal two-stage selection strategies result in scale bias and redundancy due to the mismatch between selected queries and objects in two-stage initialization.」——选择器不仅可能不准，而且偏差与**尺度**相关。

**边界 / 反例**

- N65（item 310）Focus-DETR：「these methods tend to rely on unreliable model statistics. Moreover, simply reducing the token population hinders the detection performance to a large extent」；Table 3（α=0.3）：DINO 50.9→48.2（-2.7）、DN-Deformable 48.6→47.4（-1.2）、Deformable(learnable) 45.4→43.5（-1.9）；DAM 与保留前景的相关性仅 0.5176–0.5784。
- R53（item 67）BUTR：「dynamic query primarily acts as budgeting—allocating decoder query capacity according to object density—rather than intricate query selection」；固定 query 数下 DDQ-style 空间选择与 confidence Top-K 的总 AP 相同；AI-TOD-v2 上固定 Top-K 300/600/900/1500 为 34.6/35.0/35.1/35.1（PAQI 35.1），VisDrone 300/400/600/1200 为 29.1/29.3/29.4/29.5；但 AI-TOD-v2 稠密子集上固定 K=600 仅 23.4（比 PAQI 的 29.9 低 6.5）——优势集中在少见的稠密长尾、被总 AP 稀释。
- N51（item 282）Knife：DINO 的 query embedding 稀疏度 58%，DETR/DDETR 仅约 4%；完全消融 static content queries 仍 +0.03 mgIoU / +1.15 F1（不掉点）。
- N02（item 184）Dual-R-DETR：抑制同目标 query 之间的竞争（suppressor）就 +1.0 mAP（Deformable-DETR++ 46.8→47.8）——说明「当前分数/注意力」并不能完整表达「这个候选与谁重复」。

**如何推翻**

固定同一训练好的 detector，做 2×2：{固定 K ∈ {300, 600}} × {confidence Top-K, DDQ-style 空间选择, 按密度预算 K(x)}；报告：选择器命中真值中心的召回、被选 token/query 与最终正例 query 的重合率、整体 AP、AP_vt/AP_t、稠密/稀疏子集 AP、FPS。另加仅用于诊断的 oracle 选择（用真值位置离线选择）作上限。若「预算」解释掉大部分差异（固定 K 与动态总 AP 差 ≤0.3），或选择器指标与最终 AP 不相关，则「重要性可由当前响应估出」不成立。

---

## C. 监督与迁移（假设 7–9）

### 7｜一对一二分匹配的「最优对应」就是最好的学习信号

**谁在默认它**：DETR（R17）及其几乎所有变体：Deformable DETR（R18）、DAB（S02）、DN（S03）、DINO（S04）、RT-DETR（R20）、D-FINE（S09）、RT-DETRv2（S19）等都以 Hungarian 一对一匹配为训练基石。

**原文证据**

- R17（item 13）DETR：「bipartite matching uniquely assigns predictions with ground truth boxes. Prediction with no match should yield a 'no object' (∅) class prediction.」——匹配是唯一分配，负例由未匹配位置承担。
- N68（item 316）Stable Matching：「the unstable matching in DETR is caused by a multi-optimization path problem, which is highlighted by the one-to-one matching design」；其修正后 DINO-R50 1× 50.4 AP / 2× 51.5 AP，Swin-L 63.8 AP（test-dev）。
- S03（item 366）DN-DETR：「the slow convergence results from the instability of bipartite graph matching which causes inconsistent optimization goals in early training stages」。
- N07（item 194）Beyond Hungarian：「the reliance on the Hungarian algorithm for bipartite matching ... introduces computational overhead and complicates the training dynamics」；改用 cross-attention 的隐式对应（match-free）做监督。
- N40（item 260）RTP-DETR / fractional correspondence：把一对一匹配放松为分数对应。
- S05（item 370）Group DETR：「While the naive one-to-many assignment does not work for DETR」；S06 H-DETR、S07 Co-DETR、N36 Mr. DETR、N43 RT-DETRv3 均加一对多辅助监督。
- N42（item 264）DEIM：「Dense O2O ... introduces numerous low-quality matches that could affect performance」→ 用 MAL 处理。

**边界 / 反例**

- N07、N68、N40 分别从「去掉匹配」「稳定匹配」「软化匹配」三个方向否定「一对一最优对应已足够」。
- N42（item 264）：更多正样本（Dense O2O）会带来低质量匹配，需损失函数补救；说明「正样本数量 ↑ = 学习信号 ↑」并不成立。
- S30（item 420）Gradient Surgery：多任务/多目标共享参数时存在「detrimental gradient interference」——匹配分配造成的学习路径冲突是优化问题，不因匹配在当步「最优」而消失。

**如何推翻**

固定模型状态，找出「最优匹配成本与次优匹配成本接近」的样本/查询（歧义集）。只在这些样本上改变分配（或软权重），保持 batch、增强、步数、损失尺度完全一致，再比较独立数据上的 AP、收敛曲线与 TIDE 误差分解。另做「等总正例损失权重」下 {重复同一正例, 多个相似候选, 多个互补候选} 的对照，测共享层梯度冲突。

---

### 8｜单标注框 + 类别标签足以定义目标；漏标与歧义可忽略；mAP 反映可用性

**谁在默认它**：COCO 评测协议（S10）与全部有监督检测器（R17 及其后继）；所有以 mAP/AP50 作为结论依据的论文。

**原文证据**

- S10（item 380）COCO：「Objects are labeled using per-instance segmentations to aid in precise object localization. ... 91 objects types that would be easily recognizable by a 4 year old」。
- N23（item 226）Annotator Disagreement：「High degrees of disagreement among annotators can exist for ambiguous objects, e.g. in medical images ... all existing object detectors implicitly require access to ground truth annotations for either training or evaluation.」其校准方法在保持检测精度的同时改进校准指标 4.0–11.5。
- R44（item 58）Box Size Confidence Bias：「The calibrated detections perform significantly worse with 35.7 mAP than the un-calibrated detections with 40.1 mAP」；Table 1：条件直方图分箱 35.71（−4.39）/ mAP50 53.25（−5.57）；+ Linear Interpolation 37.54（−2.56）；作者原话「This result seems to contradict our initial reasoning and formal proof.」
- R37（item 51）：mAP@0.5 与 mAP@0.5:0.95 对同一改动方向相反（P2 头：73.15→72.73 vs 54.30→55.04）。
- R43（item 57）TIDE：「we segment errors into six types and, crucially, are the first to introduce a technique for measuring the contribution of each error in a way that isolates its effect on overall performance. We show that such a representation is critical for drawing accurate, comprehensive conclusions」；并指出「many detectors (HTC, FCOS, TridentNet, RetinaNet) produce a lot of low-scoring detections (since COCO allows 100 detections per image). This results in this version of missed GT being disproportionately small for these models as compared to the rest.」
- R10（item 25）小目标综述：「poor visual appearance and noisy representation caused by the intrinsic structure of small targets」。

**边界 / 反例**

- N23：标注者分歧是系统性的，不是可以忽略的噪声；他们因此要「多标注者 + 概率检测器」。
- R44：按框尺寸条件校准会改变 mAP 排序——说明「单个标注框 + 单一置信度」的评估口径会与真实可用性脱节。
- R43 TIDE：整体 mAP 会把分类/定位/重复/背景/漏检混在一起；不分解就无法判断改动究竟改善了什么。
- R37：指标阈值选择能反转结论。

**如何推翻**

做两套受控标注扰动：① 从完整标注中随机/按尺寸定向隐藏框（模拟漏标），看负分类梯度与召回；② 把细类并为粗类或反之，看 mAP 的两种口径。同时用 TIDE 分解错误构成。若扰动造成 AP 与「训练时把它当负例」的行为出现系统性偏差，则「标注足以定义目标」不成立。

---

### 9｜额外监督、预训练、蒸馏的知识可迁移到主分支，辅助代价可在推理期无损移除

**谁在默认它**：一对多/辅助头系列（S05 Group DETR、S06 H-DETR、S07 Co-DETR、N36 Mr. DETR、N43 RT-DETRv3、N42 DEIM、N56 MS-DETR）、去噪系列（S03 DN、S04 DINO）、预训练/蒸馏（N13 Le-DETR、N67 Plain DETR、N86 Group DETR v2、N45 DEIMv2、N44 RT-DETRv4、N79 DETRDistill、N63 KD-DETR、S09 D-FINE）。

**原文证据**

- S06（item 372）H-DETR：「In inference, only the original one-to-one match branch is used, thus maintaining the end-to-end merit and the same inference efficiency of DETR.」
- S07（item 374）Co-DETR：「In inference, these auxiliary heads are discarded and thus our method introduces no additional parameters and computational cost to the original detector」。
- N36（item 252）Mr. DETR：「The auxiliary routes are removed during inference, ensuring no impact on model architecture or inference cost.」
- S05（item 370）Group DETR：「The inference process is the same as DETR trained normally and only needs one group of queries without any architecture modification.」
- N13（item 206）Le-DETR：「strong performance without the need for complex and computationally expensive pretraining」；「saving about 80% images in pre-training stage」；M/L/X 52.9/54.3/55.1 mAP（COCO Val2017）。（原文内部延迟数字不一致：摘要 4.45/5.01/6.68 ms，引言 4.73/5.01/6.68 ms，引用需注明。）
- N67（item 314）Plain DETR：MIM 预训练「proves crucial for remedying dependencies on the multi-scale feature maps」；Table 5c 单尺度 backbone C5→P4 无 MIM 48.0 → 有 MIM 50.9。
- N45（item 270）DEIMv2：「An interesting observation is that applying FGL and DDF losses to ultra-lightweight models degrades performance」；X/L/M/S 使用 DINOv3-pretrained/distilled backbones。

**边界 / 反例**

- S09（item 378）D-FINE Table 5：baseline 53.0；Logit Mimicking 52.6（−0.4）；Feature Imitation 52.9（−0.1）；baseline+FDR 53.8；GO-LSD 54.5。原句：「traditional KD methods like Logit Mimicking and Feature Imitation have proven inefficient for detection tasks and can even cause performance drops」。
- N44（item 268）RT-DETRv4 Table 3（DEIM-L baseline 53.8）：只对齐 S3 53.7、S4 53.7、S5 53.8、S3+S4+S5 53.7、Hybrid 53.8；只有 AIFI 的 F5 对齐 +0.5（54.3）。Table 6（DEIM-M 52.5）：MSE 52.7（+0.2）、Cosine 53.7（+1.2）。
- N63（item 306）KD-DETR 自己的 Table 1：基线 36.2；inconsistent distillation points 35.1（−1.1）；Similar Foreground 37.2；Similar General 37.4——蒸馏点选错会掉点。
- S06/S07 等宣称「推理零代价」只在 AP/延迟口径成立；它们没有报告训练成本、额外显存与调参成本，也没有证明「辅助分支对主分支只有收益」（N42 的低质量匹配即为反例）。

**如何推翻**

同一 student/backbone、固定 epoch/数据/评测：比较 {无辅助, 辅助头, MIM 预训练, O365 预训练, 蒸馏}，并报告训练成本与显存；对蒸馏，跟踪「教师在被蒸样本上的正确性」并按子集分别报告。若辅助头移除后 AP 有回升/推理延迟未变而 AP 不变，则「无害」成立；若某类样本上 AP 下降明显，则「可迁移」受限。

---

## D. 推理、评测与归因（假设 10–12）

### 10｜置信度分数在同类别内跨图像/跨尺寸可比，且高分候选的边际价值更高

**谁在默认它**：NMS 阈值、Top-K query 选择（RT-DETR 的 query selection、DINO 的 top-K 初始化、PaQ/N52 等）、级联延迟规则（R41）、校准方法（S29、R44、N21、N23）、所有以「按分数排序报 AP」为终点的论文。

**原文证据**

- S29（item 418）Guo 等：「We discover that modern neural networks, unlike those from a decade ago, are poorly calibrated」；温度缩放是单参数方案。
- R44（item 58）：见假设 8；校准/分箱会伤 mAP（40.10→35.71）。
- N21（item 222）： 「deep neural networks are prone to overconfident predictions, assigning high confidence scores to predictions that are likely to be inaccurate... box-level localization reflects only a measure of agreement ... calibrated confidence scores for box-level accuracy failing to capture the localization accuracy of coordinates」。
- N23（item 226）：标注歧义下，「ground truth」本身不唯一，分数需要表达预测不确定性。
- N70（item 320）Rank-DETR：「DETR ... sort them by their classification confidence scores, and select the top-ranked predictions as the final detection results ... top-ranked bounding boxes suffer from less accurate localization quality due to the misalignment between classification scores and localization accuracy」。
- R41（item 55）：见假设 2，置信度级联在「下游专家、标签噪声、分布偏移」下失效。
- R53（item 67）：AI-TOD-v2 上固定 Top-K 900/1500 均 35.1 = PAQI 的 35.1（K=600 为 35.0）；但稠密子集上固定 K=600 掉到 23.4（PAQI 29.9）——PAQI 的优势集中在稠密长尾、被总 AP 稀释；单看总 AP 会得出「高分者价值都差不多」的错误印象。

**边界 / 反例**

- R44：按框尺寸条件校准后，AP 掉 4.4 点——分数含义随尺寸漂移。
- N21：按坐标/方向拆解的定位校准表明「置信度与定位质量」不是一维对齐。
- R53：所谓「高分候选」的边际价值受密度支配，而非仅由分数决定。
- N35（item 250）DS-Det：「adding NMS further improves AP by +0.7%, demonstrating SA's performance boost is comparable to NMS」——自注意力与 NMS 在同一位置起作用（都在做去重），说明「分数排序」与「结构去重」并不独立。

**如何推翻**

固定框与类别，只改置信度：比较 {原分数, 温度缩放(单调), 全局分箱, 尺寸条件分箱}，同时报 AP、ECE、固定误报数下的召回；再按尺寸/密度分桶统计分数的区分度。若「分数排序」改变而框未动就引起 mAP 大幅变化，则分数可比性不是中性的细节；若换分数后结论不变，则假设在对应设置下成立。

---

### 11｜后处理与评测协议只是细节（NMS、最大检出数、AP 阈值、数据划分数不改变方法排序）

**谁在默认它**：几乎所有「新方法 vs SOTA」对比。RT-DETR vs YOLO 的争论（R20 vs S20）、YOLOv10 的 NMS-free 宣称、基准论文（N78 detrex）、COCO 的 maxDets=100 与 AP 平均。

**原文证据**

- R20（item 34）RT-DETR：「we observe that the speed and accuracy of YOLOs are negatively affected by the NMS... RT-DETR, the first real-time end-to-end object detector ... eliminating NMS」。
- S20（item 400）YOLOv10：「the reliance on the non-maximum suppression (NMS) for post-processing hampers the end-to-end deployment of YOLOs and adversely impacts the inference latency」——两边都把 NMS/延迟当作头号卖点。
- N35（item 250）DS-Det：SA 的去重增益「comparable to NMS」。
- R43（item 57）TIDE：「since COCO allows 100 detections per image」——评测截断本身在改变误差定义。
- R37（item 51）：mAP@0.5 与 mAP@0.5:0.95 对同一改动方向相反。
- R35（item 49）的反面范例：「under pre-specified hypotheses, calibration-only tuning and a single evaluation on held-out test data」；「All comparisons use one evaluation code path per data...」——把评测协议当成实验设计的一部分。
- N78（item 336）detrex：「the current field lacks a unified and comprehensive benchmark specifically tailored for DETR-based models」——benchmark 不统一是公开问题。
- R36（item 50）：在 call-matched（等预算）下比较裁剪策略，而不是「固定 2×2 tile」。

**边界 / 反例**

- 上面每一条都是对「协议是细节」的反例：换 maxDets、换 AP 阈值、换 NMS、换预算匹配方式，都能让排名或结论翻转。
- R35 的 DOTA 结果（4.3–5.6 mAP50 的切片优势）与 VisDrone 结果（单次 2048 胜）说明「在哪个数据划分上评测」本身决定结论方向。

**如何推翻**

做一个协议矩阵：maxDets ∈ {100, 300, 1500} × NMS 开/关 × (AP vs AP50) × (eval code path 统一)，同一组模型重评。若任一方法的排名在协议切换时翻转，说明「协议是细节」不成立；报告中必须写明协议。

---

### 12｜单模块消融的 AP 变化可归因于该模块声称的机制，且不同设置的 AP 可直接比较

**谁在默认它**：几乎所有 DETR 变体的消融表与跨论文排名：Sparse DETR（R23）、Focus-DETR（N65）、DS-Det（N35）、Dual-R-DETR（N02）、Knife（N51）、ReDHF（N16）、Mask DINO（N74）vs Plain DETR（N67）、RT-DETRv4（N44）、KD-DETR（N63）……以及把别人的 AP 拿来做比较的所有论文。

**原文证据**

- N65（item 310）vs R23（item 37）：「same α=0.3」加到不同模型结果不同：Sparse DETR 报告 10% encoder tokens 仍优于 Deformable DETR；Focus-DETR 报告同一稀疏化使 DINO 50.9→48.2、DN 48.6→47.4、Deformable(learnable) 45.4→43.5。Focus-DETR 原句：「these methods tend to rely on unreliable model statistics」。
- N51（item 282）Knife：「model-specific resilience patterns: while DETR is particularly sensitive to ablations in encoder MHSA and decoder MHCA, DDETR's multi-scale deformable attention enhances robustness, and DINO exhibits the greatest resilience ...」；同一模块的消融结果随架构而变。
- R53（item 67）BUTR：把动态 query 的消融重写为「budgeting rather than intricate query selection」；消融显示 Mask/NMS 去掉总 AP 不变（±0.0），去掉 Split 掉 2.3–2.4。
- R35（item 49）：「much of the benefit attributed to slicing is a resolution effect」——隐藏变量才是真因。
- R37（item 51）：类别粒度是隐藏变量（P2 头无效；粗类 89.7%）。
- N44（item 268）RT-DETRv4：对齐位置（只 F5）与损失（cosine 1.2 vs MSE 0.2）决定「蒸馏」是否有效。
- R44（item 58）：「This result seems to contradict our initial reasoning and formal proof.」
- N74（item 328）vs N67（item 314）：多尺度解码器的收益随 backbone/预训练/算子变化（+4.7 vs 0）。

**边界 / 反例**

- 上面每一条都表明：机制归因需要事先声明中间量、做因子设计并固定预算；单臂 AP 差不能证明机制。
- N42（item 264）：Dense O2O 的 AP 增益可被 MAL 损失改写——同一改动下「增益」来源随损失函数而变。

**如何推翻（判据）**

针对一个改动，先写「若机制为真，应观察到哪些中间量变化」（例如「缓解 query 竞争」→ 同预算下独立覆盖增加、相邻实例误伤减少；「缓解分辨率不足」→ 按尺寸分桶的小目标 AP 升、大目标不变）。做 2×2/因子设计，固定 batch/增强/epoch/损失尺度，报最终 AP + 中间量 + TIDE 分解。若中间量不动而 AP 升，或换一个可控变量（分辨率/聚类粒度/预训练）能复现大部分增益，则机制归因不成立。

---

## 最值得优先检验的 3 条（对应仓库 `AGENTS.md` 第 7 条）

1. **分辨率与测试分布（假设 1 + 3）**：先做「训练分辨率 × 测试分辨率」矩阵与「单次高分辨率 vs 切片」对照。这能一次性回答：所谓的切片收益是否只是分辨率效应；在什么分辨率匹配条件下结论翻转。这是 E1 的前置，成本最低、结论最硬。
2. **浅层特征与融合方式（假设 4 + 5）**：按 `AGENTS.md` 的原文，分别检验「加入浅层特征有效」与「动态权重优于固定融合」，允许两项都被否定。做法是 2×2×2 因子（浅层注入 × 类别粒度 × 尺寸）和四臂融合对照（原版/固定/共享标量/动态）；报告 AP@0.5、AP@0.5:0.95 与按尺寸分桶 AP，而不是只报一个总 mAP。
3. **选择器 vs 预算 + 评测协议（假设 6 + 11 + 12）**：在 AI-TOD-v2 / VisDrone 上用 {固定 K} × {confidence Top-K, 空间选择, 密度预算} 的 2×2 对照，同时固定 maxDets/AP 阈值/NMS 协议。若固定 K=900/1500 就能复现总 AP（且稠密子集不掉点），则该方向应让位给「预算」而非「选择机制」。

---

## 与上一轮（PR #2）的对照

| 主题 | 上一轮（PR #2） | 本轮 |
|---|---|---|
| 标注与监督完整性 | 第 1 条（漏标可安全当负例） | 第 8 条（含标注者分歧、AP 口径、TIDE） |
| 匹配 | 第 4、5 条（当前匹配能指导学习、稳定=一致） | 第 7 条（匹配最优=学习最优；含 match-free、稳定匹配、多对一） |
| 额外正监督 | 第 6 条 | 第 9 条（把辅助监督、预训练、蒸馏放同一「可迁移性」假设下） |
| 查询数量 / 候选评分 | 第 7、8 条 | 第 6 条（token/位置重要性可估）与第 10 条（置信度可比） |
| 分辨率与放大 | 未作为独立假设（R32/R25/R34 仅在 #9 证据中出现） | **第 1、2、3 条** |
| 浅层特征与特征融合 | 未覆盖 | **第 4、5 条（新增）** |
| token 稀疏化 / 选择器 | 第 7、8、9 条部分涉及 | 第 6 条（对象是 token/位置重要性估计） |
| NMS / 评测协议 | 未覆盖（第 12 条只谈 AP 归因） | **第 11 条** |
| 机制归因 | 第 12 条 | 第 12 条（独立证据：N65/R23、N51、R53、R35、R37） |

两轮在第 7、8、10、12 条附近主题相近，但本轮的证据来自 176 篇全文中的不同论文（如 N52 Salience DETR 的「scale bias」、R43 TIDE 的「COCO 允许 100 个检测」、N70 Rank-DETR 的排序错位、S30 的梯度干扰），并新增覆盖 5 个主题（1、3、4、5、11）；另 2 条（2、6）与上一轮第 8、9 条部分交叉，但分析对象不同（区域放大、token/位置重要性）。

---

## 引用清单

| 编号 | itemID | 作者 年份 | 题名 | 链接 |
|---|---:|---|---|---|
| N01 | 182 | Zhengjian Kang 2026 | PaQ-DETR: Learning Pattern and Quality-Aware Dynamic Queries for Object Detection | [2603.06917](https://arxiv.org/abs/2603.06917) |
| N02 | 184 | Ye Zhang 2026 | Dual-R-DETR: Resolving Query Competition with Pairwise Routing in Transformer Decoders | [2512.13876](https://arxiv.org/abs/2512.13876) |
| N07 | 194 | Shoumeng Qiu 2026 | Beyond Hungarian: Match-Free Supervision for End-to-End Object Detection | [2603.08514](https://arxiv.org/abs/2603.08514) |
| N13 | 206 | Jiannan Huang 2026 | Le-DETR: Revisiting Real-Time Detection Transformer with Efficient Encoder Design | [2602.21010](https://arxiv.org/abs/2602.21010) · [出处](https://openaccess.thecvf.com/content/CVPR2026F/papers/Huang_Revisiting_Real-Time_Detection_Transformer_with_Efficient_Encoder_Design_CVPRF_2026_paper.pdf) |
| N15 | 210 | Zixiao Wen 2026 | D³R-DETR: DETR with Dual-Domain Density Refinement for Tiny Object Detection in Aerial Images | [2601.02747](https://arxiv.org/abs/2601.02747) |
| N16 | 212 | Zehao Wang 2026 | Reviving the Discarded High-Resolution Feature for Transformer-Based Tiny Object Detection | [2611.07994](https://arxiv.org/abs/2611.07994) |
| N18 | 216 | Chao Dong 2026 | DAMoE-DETR: Adaptive Mixture-of-Experts Feature Transformation for Density-Heterogeneous Tiny Object Detection | [2612.18621](https://arxiv.org/abs/2612.18621) |
| N21 | 222 | Juyong Lee 2026 | Rethinking Detection Calibration: A Coordinate and Direction Perspective | [2607.29040](https://arxiv.org/abs/2607.29040) |
| N23 | 226 | Zhi Qin Tan 2026 | Calibrating Probabilistic Object Detectors with Annotator Disagreement | [2605.24722](https://arxiv.org/abs/2605.24722) |
| N35 | 250 | Guiping Cao 2025 | DS-Det: Single-Query Paradigm and Attention Disentangled Learning for Flexible Object Detection | [2507.19807](https://arxiv.org/abs/2507.19807) |
| N36 | 252 | Zhang 2025 | Mr. DETR: Instructive Multi-Route Training for Detection Transformers | [论文集](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_Mr._DETR_Instructive_Multi-Route_Training_for_Detection_Transformers_CVPR_2025_paper.pdf) |
| N40 | 260 | Masoumeh Zareapoor 2025 | Fractional Correspondence Framework in Detection Transformer | [2503.04107](https://arxiv.org/abs/2503.04107) |
| N42 | 264 | Shihua Huang 2025 | DEIM: DETR with Improved Matching for Fast Convergence | [2412.04234](https://arxiv.org/abs/2412.04234) · [出处](https://openaccess.thecvf.com/content/CVPR2025/papers/Huang_DEIM_DETR_with_Improved_Matching_for_Fast_Convergence_CVPR_2025_paper.pdf) |
| N43 | 266 | Shuo Wang 2025 | RT-DETRv3: Real-time End-to-End Object Detection with Hierarchical Dense Positive Supervision | [2409.08475](https://arxiv.org/abs/2409.08475) · [出处](https://openaccess.thecvf.com/content/WACV2025/papers/Wang_RT-DETRv3_Real-Time_End-to-End_Object_Detection_with_Hierarchical_Dense_Positive_Supervision_WACV_2025_paper.pdf) |
| N44 | 268 | Zijun Liao 2025 | RT-DETRv4: Painlessly Furthering Real-Time Object Detection with Vision Foundation Models | [2510.25257](https://arxiv.org/abs/2510.25257) |
| N45 | 270 | Shihua Huang 2025 | Real-Time Object Detection Meets DINOv3 | [2509.20787](https://arxiv.org/abs/2509.20787) |
| N46 | 272 | Marius Dähling 2025 | CrowdQuery: Density-Guided Query Module for Enhanced 2D and 3D Detection in Crowded Scenes | [2509.08738](https://arxiv.org/abs/2509.08738) |
| N51 | 282 | Nils Hütten 2025 | Detection Transformers Under the Knife: A Neuroscience-Inspired Approach to Ablations | [2507.21723](https://arxiv.org/abs/2507.21723) |
| N52 | 284 | Xiuquan Hou 2024 | Salience DETR: Enhancing Detection Transformer with Hierarchical Salience Filtering Refinement | [2403.16131](https://arxiv.org/abs/2403.16131) |
| N56 | 292 | Zhao 2024 | MS-DETR: Efficient DETR Training with Mixed Supervision | [论文集](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_MS-DETR_Efficient_DETR_Training_with_Mixed_Supervision_CVPR_2024_paper.pdf) |
| N63 | 306 | Yu Wang 2024 | KD-DETR: Knowledge Distillation for Detection Transformer with Consistent Distillation Points Sampling | [2211.08071](https://arxiv.org/abs/2211.08071) |
| N65 | 310 | Dehua Zheng 2023 | Less is More: Focus Attention for Efficient DETR | [2307.12612](https://arxiv.org/abs/2307.12612) |
| N67 | 314 | Lin 2023 | DETR Does Not Need Multi-Scale or Locality Design | [论文集](https://openaccess.thecvf.com/content/ICCV2023/papers/Lin_DETR_Does_Not_Need_Multi-Scale_or_Locality_Design_ICCV_2023_paper.pdf) |
| N68 | 316 | Shilong Liu 2023 | Detection Transformer with Stable Matching | [2304.04742](https://arxiv.org/abs/2304.04742) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Liu_Detection_Transformer_with_Stable_Matching_ICCV_2023_paper.pdf) |
| N70 | 320 | Yifan Pu 2023 | Rank-DETR for High Quality Object Detection | [2310.08854](https://arxiv.org/abs/2310.08854) |
| N74 | 328 | Feng Li 2023 | Mask DINO: Towards A Unified Transformer-based Framework for Object Detection and Segmentation | [2206.02777](https://arxiv.org/abs/2206.02777) · [出处](https://openaccess.thecvf.com/content/CVPR2023/papers/Li_Mask_DINO_Towards_a_Unified_Transformer-Based_Framework_for_Object_Detection_CVPR_2023_paper.pdf) |
| N78 | 336 | Tianhe Ren 2023 | detrex: Benchmarking Detection Transformers | [2306.07265](https://arxiv.org/abs/2306.07265) |
| N79 | 338 | Jiahao Chang 2023 | DETRDistill: A Universal Knowledge Distillation Framework for DETR-families | [2211.10156](https://arxiv.org/abs/2211.10156) |
| N86 | 352 | Qiang Chen 2022 | Group DETR v2: Strong Object Detector with Encoder-Decoder Pretraining | [2211.03594](https://arxiv.org/abs/2211.03594) |
| S02 | 364 | Shilong Liu 2022 | DAB-DETR: Dynamic Anchor Boxes are Better Queries for DETR | [2201.12329](https://arxiv.org/abs/2201.12329) |
| S03 | 366 | Feng Li 2022 | DN-DETR: Accelerate DETR Training by Introducing Query DeNoising | [2203.01305](https://arxiv.org/abs/2203.01305) |
| S04 | 368 | Hao Zhang 2023 | DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection | [2203.03605](https://arxiv.org/abs/2203.03605) · [出处](https://dblp.org/rec/conf/iclr/0097LL000NS23.html) |
| S05 | 370 | Qiang Chen 2023 | Group DETR: Fast DETR Training with Group-Wise One-to-Many Assignment | [2207.13085](https://arxiv.org/abs/2207.13085) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Chen_Group_DETR_Fast_DETR_Training_with_Group-Wise_One-to-Many_Assignment_ICCV_2023_paper.pdf) |
| S06 | 372 | Ding Jia 2023 | DETRs with Hybrid Matching | [2207.13080](https://arxiv.org/abs/2207.13080) · [出处](https://openaccess.thecvf.com/content/CVPR2023/papers/Jia_DETRs_With_Hybrid_Matching_CVPR_2023_paper.pdf) |
| S07 | 374 | Zhuofan Zong 2023 | DETRs with Collaborative Hybrid Assignments Training | [2211.12860](https://arxiv.org/abs/2211.12860) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Zong_DETRs_with_Collaborative_Hybrid_Assignments_Training_ICCV_2023_paper.pdf) |
| S09 | 378 | Yansong Peng 2025 | D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement | [2410.13842](https://arxiv.org/abs/2410.13842) · [出处](https://openreview.net/forum?id=MFZjrTFE7h) |
| S10 | 380 | Tsung-Yi Lin 2014 | Microsoft COCO: Common Objects in Context | [1405.0312](https://arxiv.org/abs/1405.0312) |
| S19 | 398 | Wenyu Lv 2024 | RT-DETRv2: Improved Baseline with Bag-of-Freebies for Real-Time Detection Transformer | [2407.17140](https://arxiv.org/abs/2407.17140) · [出处](https://dblp.org/rec/journals/corr/abs-2407-17140.html) |
| S20 | 400 | Ao Wang 2024 | YOLOv10: Real-Time End-to-End Object Detection | [2405.14458](https://arxiv.org/abs/2405.14458) |
| S28 | 416 | Yongming Rao 2021 | DynamicViT: Efficient Vision Transformers with Dynamic Token Sparsification | [2106.02034](https://arxiv.org/abs/2106.02034) |
| S29 | 418 | Chuan Guo 2017 | On Calibration of Modern Neural Networks | [1706.04599](https://arxiv.org/abs/1706.04599) |
| S30 | 420 | Tianhe Yu 2020 | Gradient Surgery for Multi-Task Learning | [2001.06782](https://arxiv.org/abs/2001.06782) |
| R01 | 16 | Harel & Bentin 2009 | Stimulus type, level of categorization, and spatial-frequencies utilization: implications for perceptual categorization hierarchies | [10.1037/a0013621](https://pubmed.ncbi.nlm.nih.gov/19653764/) |
| R02 | 17 | Ashtiani 等 2017 | Object Categorization in Finer Levels Relies More on Higher Spatial Frequencies and Takes Longer | [10.3389/fpsyg.2017.01261](https://pubmed.ncbi.nlm.nih.gov/28790954/) |
| R03 | 18 | Torralba 2009 | How many pixels make an image? | [10.1017/S0952523808080930](https://pubmed.ncbi.nlm.nih.gov/19216820/) |
| R06 | 21 | M. Zhu 等 2021 | Dynamic Resolution Network | [arXiv:2106.02898](https://arxiv.org/abs/2106.02898) |
| R08 | 23 | Chin 等 2019 | AdaScale: Towards Real-time Video Object Detection Using Adaptive Scaling | [arXiv:1902.02910](https://arxiv.org/abs/1902.02910) |
| R10 | 25 | Cheng 等 2023 | Towards Large-Scale Small Object Detection: Survey and Benchmarks | [10.1109/TPAMI.2023.3290594](https://arxiv.org/abs/2207.14096) |
| R13 | 28 | Lin 等 2017 | Feature Pyramid Networks for Object Detection | [原入口](https://openaccess.thecvf.com/content_cvpr_2017/papers/Lin_Feature_Pyramid_Networks_CVPR_2017_paper.pdf) |
| R14 | 29 | Singh & Davis 2018 | An Analysis of Scale Invariance in Object Detection – SNIP | [原入口](https://openaccess.thecvf.com/content_cvpr_2018/CameraReady/0552.pdf) |
| R15 | 30 | S. Liu 等 2019 | Learning Spatial Fusion for Single-Shot Object Detection | [arXiv:1911.09516](https://arxiv.org/abs/1911.09516) |
| R16 | 31 | Touvron 等 2019 | Fixing the train-test resolution discrepancy | [arXiv:1906.06423](https://arxiv.org/abs/1906.06423) |
| R17 | 13 | Carion 等 2020 | End-to-End Object Detection with Transformers | [arXiv:2005.12872](https://arxiv.org/abs/2005.12872) |
| R18 | 32 | X. Zhu 等 2021 | Deformable DETR: Deformable Transformers for End-to-End Object Detection | [arXiv:2010.04159](https://arxiv.org/abs/2010.04159) |
| R20 | 34 | Zhao 等 2024 | DETRs Beat YOLOs on Real-time Object Detection | [arXiv:2304.08069](https://arxiv.org/abs/2304.08069) |
| R21 | 35 | J. Huang & H. Wang 2024 | Small Object Detection by DETR via Information Augmentation and Adaptive Feature Fusion | [arXiv:2401.08017](https://arxiv.org/abs/2401.08017) |
| R22 | 36 | 2025 | TS-DETR: Multi-scale DETR for traffic sign detection and recognition | [10.1016/j.patrec.2025.01.027](https://doi.org/10.1016/j.patrec.2025.01.027) |
| R23 | 37 | Roh 等 2022 | Sparse DETR: Efficient End-to-End Object Detection with Learnable Sparsity | [arXiv:2111.14330](https://arxiv.org/abs/2111.14330) |
| R24 | 38 | Y.-X. Huang 等 2024 | DQ-DETR: DETR with Dynamic Query for Tiny Object Detection | [arXiv:2404.03507](https://arxiv.org/abs/2404.03507) |
| R25 | 39 | Gao 等 2018 | Dynamic Zoom-in Network for Fast Object Detection in Large Images | [arXiv:1711.05187](https://arxiv.org/abs/1711.05187) |
| R26 | 40 | Najibi 等 2019 | AutoFocus: Efficient Multi-Scale Inference | [原入口](https://openaccess.thecvf.com/content_ICCV_2019/papers/Najibi_AutoFocus_Efficient_Multi-Scale_Inference_ICCV_2019_paper.pdf) |
| R27 | 41 | Uzkent、Yeh、Ermon 2020 | Efficient Object Detection in Large Images using Deep Reinforcement Learning | [arXiv:1912.03966](https://arxiv.org/abs/1912.03966) |
| R28 | 42 | 2021 | Selective region enlargement network for fast object detection in high resolution images | [10.1016/j.neucom.2021.08.015](https://doi.org/10.1016/j.neucom.2021.08.015) |
| R29 | 43 | Xu、Li、Wang 2023 | AdaZoom: Towards Scale-Aware Large Scene Object Detection | [10.1109/TMM.2022.3178871](https://doi.org/10.1109/TMM.2022.3178871) |
| R30 | 44 | Thavamani 等 2021 | FOVEA: Foveated Image Magnification for Autonomous Navigation | [arXiv:2108.12102](https://arxiv.org/abs/2108.12102) |
| R31 | 45 | C. Yang 等 2022 | QueryDet: Cascaded Sparse Query for Accelerating High-Resolution Small Object Detection | [arXiv:2103.09136](https://arxiv.org/abs/2103.09136) |
| R32 | 46 | Akyon 等 2022 | Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection | [arXiv:2202.06934](https://arxiv.org/abs/2202.06934) |
| R33 | 47 | Meethal 等 2023 | Cascaded Zoom-in Detector for High Resolution Aerial Images | [arXiv:2303.08747](https://arxiv.org/abs/2303.08747) |
| R34 | 48 | J. Chen 等 2026 | MRU-YOLO: Marginal-Utility-Guided Selective Local Re-Observation for Small-Object Detection in UAV Imagery | [10.3390/rs18162680](https://www.mdpi.com/2072-4292/18/16/2680) |
| R35 | 49 | Becker 等 2026 | When Does Sliced Inference Pay Off? Resolution, Tiling and Dense Fusion for Small Object Detection | [arXiv:2611.12657](https://arxiv.org/abs/2611.12657) |
| R36 | 50 | C. Zhou 等 2026 | GRAIN: Shared-Budget Complementary Re-observation for Object Detection | [arXiv:2611.30770](https://arxiv.org/abs/2611.30770) |
| R37 | 51 | J. Liu 等 2026 | A Coarse-to-Fine Cascade for Fine-Grained Small-Object Traffic Sign Detection: Revisiting the Category-Granularity Bottleneck | [10.3390/s26227097](https://www.mdpi.com/1424-8220/26/22/7097) |
| R41 | 55 | Jitkrittum 等 2023 | When Does Confidence-Based Cascade Deferral Suffice? | [10.52202/075280-0431](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1f09e1ee5035a4c3fe38a5681cae5815-Abstract-Conference.html) |
| R43 | 57 | Bolya 等 2020 | TIDE: A General Toolbox for Identifying Object Detection Errors | [arXiv:2008.08115](https://arxiv.org/abs/2008.08115) |
| R44 | 58 | Gilg 等 2023 | The Box Size Confidence Bias Harms Your Object Detector | [原入口](https://openaccess.thecvf.com/content/WACV2023/papers/Gilg_The_Box_Size_Confidence_Bias_Harms_Your_Object_Detector_WACV_2023_paper.pdf) |
| R51 | 65 | 2025 | Adaptive DETR: A framework with dynamic sampling points and feature-guided adaptive attention updates | [10.1016/j.cviu.2025.104481](https://doi.org/10.1016/j.cviu.2025.104481) |
| R52 | 66 | 2026 | DG-DETR: Density-guided dynamic query detection transformer for efficient tiny object detection | [10.1016/j.imavis.2026.106190](https://doi.org/10.1016/j.imavis.2026.106190) |
| R53 | 67 | Y. Zhang 等 2026 | Dynamic Query as Budgeting for Tiny Object Detection | [arXiv:2610.33430](https://arxiv.org/abs/2610.33430) |
| R54 | 68 | Do、Nguyen、Truong 2026 | Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference | [arXiv:2612.05322](https://arxiv.org/abs/2612.05322) |
| R55 | 69 | Qi 等 2021 | Multi-Scale Aligned Distillation for Low-Resolution Detection | [原入口](https://openaccess.thecvf.com/content/CVPR2021/papers/Qi_Multi-Scale_Aligned_Distillation_for_Low-Resolution_Detection_CVPR_2021_paper.pdf) |
| R56 | 70 | T. Wang 等 2026 | Adaptive Image Zoom-in with Bounding Box Transformation for UAV Object Detection | [10.1016/j.isprsjprs.2026.01.036](https://arxiv.org/abs/2602.07512) |

---

## 局限

- 12 条假设是分析者从方法默认中反推的表述，不是作者原话；每条都能被更强的条件限制（表中已给边界）。
- 全部数字、表号、原句均来自 Zotero 中 176 篇 PDF 的提取全文并回读核对；没有重跑任何实验，也不对论文之间的分歧做「谁对」的裁判。
- 全库显式「assume」语句仅 45 篇 90 处——「共同依赖」是就主流做法的默认选择而言，不是说每篇都写了这句话。
- 本轮与上一轮（PR #2）是并行、独立的两次提取；重合主题上的表述差异来自证据集和切分方式不同，不是对上一轮的修订。

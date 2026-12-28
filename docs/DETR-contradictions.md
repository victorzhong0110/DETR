# DETR 文献库中相互矛盾的实验结论

**语料**：`victorzhong0110/DETR` 的 `docs/DETR-bibliography.md`（176 条书目）与本地 Zotero 集合「DETR 文献 176 篇（全文 · 2026-12-28）」（176 条、各 1 个 PDF 附件）逐条对齐后，对 176 篇 PDF 做了全文提取（共 10,119,207 字符、2,658 页，无低文本量论文），用正则工具逐主题检索并回读原文核验。

**产出**：筛出 **12 组**方向相反或归因冲突的结论；另有 6 组「看似矛盾」经核对后排除。每条结论都附原文数字、表号或原句；`DETR-contradictions.json`（同目录）是同一内容的机器可读版本。

**分级口径**

| 级别 | 含义 |
|---|---|
| **A** | 同一任务/基准上方向相反，且对照实验直接检验了同一机制 |
| **B** | 结论相反但存在明确控制变量（backbone、数据集目标尺寸、损失/损失对齐方式、协议等），泛化宣称被限制 |
| **C** | 对同一现象给出不同的「主要原因」，彼此不完全互斥但无同设置互证 |

**一句话总览**：12 组里只有 2 组达到 A 级（切片推理、动态 query 机制），其余多数是「变量没控住」导致的条件矛盾；对你仓库的「多尺度融合」假设，文献给的是**边界条件**而不是结论——尤其没有任何库内论文在同等预算下证明「固定融合优于动态权重」。

---

## 0. 仓库与 Zotero 的一致性

- 数量一致：书目 176 条 ↔ Zotero 集合 176 条、均有全文 PDF，编号已全部映射（172 条自动匹配 + 4 条手工映射）。
- 状态不一致：书目表把 **R22、R28、R51、R52** 四行标为「待补全文」，但本地 Zotero 这 4 篇现在都有全文（已参与本次分析）。仓库文档落后于 Zotero 导入状态。
- 4 篇因此只在书目占位行出现、没有单独条目行（题名/作者/年份/链接来自占位行）。本报告引用它们的证据全部来自 Zotero 全文。
- Zotero 另有一个子集合「DETR 小目标检测与多尺度视觉（56篇）」（57 条）与 chaos（2 条），不影响 176 篇主集合。

---

## 1. 矛盾速览（12 组）

| # | 主题 | 冲突双方 | 级别 | 关键控制变量 / 判定 |
|---|---|---|---|---|
| 1 | 切片推理 vs 单次高分辨率 | SAHI R32、MRU-YOLO R34、GRAIN R36、Cascaded Zoom-in R33、AdaZoom R29 ↔ R35 | **A** | R35 把分辨率设为显式变量：VisDrone 上 2048 单次胜 1280+切片 2.8–3.5 AP(val)；切片收益多为分辨率效应；DOTA 图像远超可训练分辨率时切片才划算 |
| 2 | 动态 query：选哪些 vs 预算多少 | DQ-DETR R24、DG-DETR R52、CrowdQuery N46 ↔ BUTR R53 | **A** | BUTR 受控消融：固定 query 数下 DDQ 式空间选择 = confidence Top-K 总 AP；Dome-DETR 去 MASK/NMS 不掉点，去 SPLIT 掉 2.3–2.4；固定 Top-K 600≈PAQI 总体 AP |
| 3 | 解码器多尺度特征：必要 vs 可移除 | Mask DINO N74、ReDHF N16 ↔ Plain DETR N67 | B | backbone（层次化 Swin / ResNet）、解码器算子（全局注意力+BoxRPB+MIM / deformable）、目标尺寸（COCO / AI-TOD、VisDrone） |
| 4 | 小目标瓶颈：加 P2 高分辨率头 vs 类别粒度 | ReDHF N16、QueryDet R31、R35 ↔ R37（TT100K） | B | 同一 YOLO26n 加 P2：73.1→72.7（mAP@0.5）但 mAP@0.5:0.95 54.30→55.04；瓶颈是细粒度类间混淆 |
| 5 | 解码器自注意力（SA）：重要 vs 可删 | DS-Det N35、Dual-R-DETR N02 ↔ Knife N51 | B | 权重按比例消融 ≠ 整模块移除；SA 既有去重收益也有 query 竞争代价；模型/训练设置不同 |
| 6 | 编码器 token 稀疏化：几乎不掉点 vs 显著掉点 | Sparse DETR R23 ↔ Focus-DETR N65 | B | Sparse DETR 在 Deformable-DETR 上 10% token 仍胜基线；相同 α=0.3 加到 DINO 掉 2.7、DN 掉 1.2（可学习 query 下选择不可靠） |
| 7 | DETR 慢收敛的主因 | TSP N90 / Conditional S01 / DAB S02 / DN S03 / Group S05、H S06、Co S07 / Efficient DETR S12 | **C** | 交叉注意力、内容嵌入、可学习 query、二分匹配不稳定、正样本稀疏、容器随机初始化——各自 Ablation 只在自家设置里成立 |
| 8 | 分辨率方向：降低有时更好 vs 提高更划算 | DRNet R06、AdaScale R08、SNIP R14 ↔ R35 | B | 任务/目标视尺寸不同：视频分类/通用检测 vs 航拍小目标；最优分辨率非单调 |
| 9 | 蒸馏：普适增益 vs 无效甚至掉点 | KD-DETR N63、DETRDistill N79 ↔ D-FINE S09、RT-DETRv4 N44 | B | 跨容量 teacher-student + consistent points ≠ 同模型自蒸馏/朴素 logit mimicking；对齐位置（只 F5 有效，S3/S4/S5 无增益）与损失（cosine +1.2 vs MSE +0.2）决定成败 |
| 10 | 预训练：不必要 vs 关键 | Le-DETR N13 ↔ Plain DETR N67、Group DETR v2 N86、DEIMv2 N45、RT-DETRv4 N44 | B/C | 目标/预算不同：实时小模型用 IN-1K+COCO 追平大预训练；极限精度/无强先验架构依赖 MIM/O365/VFM |
| 11 | 半监督检测 SOTA 归属 | Semi-DETR N73 ↔ Practical Insights N11 | B | 协议不同（标准 COCO 百分比标签 vs k-shot 每类平衡）；1-shot MixPL 8.80 vs Semi-DETR 6.00；150-shot COCO Semi-DETR 42.20 反超 41.60 |
| 12 | 置信度校准是否伤 mAP | Box Size Confidence Bias R44 ↔ N23、On Calibration S29 | B | 检测 AP 依赖置信度排序；带平坦区的直方图分箱把排序打平 → -4.4 mAP；单调映射（温度缩放）保 argmax |

---

## 2. 逐组详细证据

### A-1 切片推理（sliced inference）是否有效 —— 同基准方向相反

**一方：切片推理显著提升小目标检测（R32 SAHI, item 46, Akyon 等 2022, arXiv:2202.06934）**

- 切片尺寸 640×640 与 400×400，25% 重叠。
- 原句：「As seen from Table 1, SAHI increases object detection AP by 6.8%, 5.1% and 5.3%.」；再加 SF 后累计 +12.7% / 13.4% / 14.5%（FCOS / VFNet / TOOD）。
- 基线是常规整图推理（常规输入分辨率、无切片）。

**同向阵营（基线同样是低分辨率整图）**

- R34 MRU-YOLO（item 48, J. Chen 等 2026, MDPI *Remote Sensing* 18(16):2680）：相对 YOLO11n-640，mAP50–95 在 SeaDronesSee ODv2 +2.32、VisDrone2019-DET +3.28 个百分点（三次独立运行）。
- R29 AdaZoom（item 43, Xu 等 2023, DOI 10.1109/TMM.2022.3178871）：VisDrone2019 上 AP +4.64%。
- R33 Cascaded Zoom-in（item 47, Meethal 等 2023, arXiv:2303.08747）、R36 GRAIN（item 50, arXiv:2611.30770）：动态裁剪/重观测在 call-matched 预算下优于均匀切片（GRAIN 图 1：相对 call-matched Tile 的 AP 均值增益 COCO +0.93、CrowdHuman +3.26、VisDrone +0.65）。

**另一方：单次高分辨率胜过切片+融合（R35 When Does Sliced Inference Pay Off?, item 49, Becker 等 2026, arXiv:2611.12657）**

- 原句：「For every detector that could be trained at 2048 px (all but YOLOv12m), the single pass beats the 1280 px pass with tiles and box fusion, by 2.8–3.5 AP on val and 1.8–3.1 AP on test-dev (Tab. 1); standard SAHI is the weakest configuration.」
- 等算力对照：YOLOv10s@2048（128 GFLOPs）胜 YOLOv10m@1280（136 GFLOPs）+1.7 AP(val) / +1.6 AP(test-dev)；YOLO26s@2048 胜 YOLO26m@1280 +1.0 / +0.6，且算力少 20%（126 vs 157 GFLOPs）。
- 反例边界（DOTA，图像远超可训练分辨率）：「tiles with SCAHI beat the best single pass for every detector, by 4.3 to 5.6 mAP50 at 2048 px」。

**判定与调和**：这是「切片收益」与「分辨率收益」被混用造成的 A 级冲突。SAHI 一类工作的对照是**低分辨率整图**，R35 的对照是**同/更高分辨率的单次前向**；把分辨率固定后，切片在可训练分辨率内不占优。对你的项目：任何「放大/切片/动态分辨率」的收益必须对照 matched-resolution 或 matched-compute 的单次前向，否则无法区分机制。

---

### A-2 动态 query：关键在「选哪些」还是「给多少预算」

**一方：query 选择 / 计数机制本身是性能来源**

- R24 DQ-DETR（item 38, Y.-X. Huang 等 2024, arXiv:2404.03507）：categorical counting + dynamic query selection + feature enhancement；AI-TOD-v2 上 30.2 AP（比 DINO-DETR* 25.9 高 +4.3，APvt 15.3 / APt 30.5 / APs 36.5 / APm 44.6）。消融（CC/DQS/FE）：25.9 → 28.1 / 29.1 → 30.2。
- R52 DG-DETR（item 66, S. Wang & W. Yang 2026, DOI 10.1016/j.imavis.2026.106190）：density-guided dynamic query；VisDrone 29.5 AP、AI-TOD 28.2 AP、UAVDT 19.2 AP；摘要称 "validating the effectiveness of density-guided query allocation"。
- N46 CrowdQuery（item 272, M. Dähling 2025, arXiv:2509.08738）：密度引导 query 模块，面向拥挤场景的 2D/3D 检测。

**另一方：动态 query 主要是「预算分配」，选择机制无关（R53 BUTR, item 67, Y. Zhang 等 2026, arXiv:2610.33430）**

- 原句：「We disentangle these effects and show that dynamic query primarily acts as budgeting—allocating decoder query capacity according to object density—rather than intricate query selection.」
- 原句：「when the query count is held fixed, replacing confidence-ranked Top-K with spatially distinct query selection yields the same overall AP on both AI-TOD-v2 and VisDrone (App. A)」。
- 受控消融（Dome-DETR PAQI）：完整 35.1 AP（AI-TOD-v2）/ 29.3（VisDrone）；去 Mask 35.1(±0.0) / 29.3；去 NMS 35.1 / 29.3；去 Split 32.8(−2.3) / 29.2(−0.1)。
- 固定预算 Top-K：AI-TOD-v2 上 K=300/600/900 为 34.6 / 35.0 / 35.1；VisDrone 上 K=300/400/600 为 29.1 / 29.3 / 29.4。作者也承认「PAQI's advantage over a fixed budget sufficient for the majority of images is concentrated on the rare high-density tail and largely obscured by overall AP」。
- BUTR-L：35.7 AP @47.8 FPS（AI-TOD-v2）、29.8 AP @42.1 FPS（VisDrone），800×800，T4。

**判定与调和**：A 级冲突，但注意**不要直接拿 DQ-DETR 的 30.2 与 BUTR 的 35.7 比较**（backbone、训练设置、评测协议不同），应只采用 BUTR 的**受控消融**作为机制证据。它并不否定「密度高时多给 query 有用」——反而承认了这点；它否定的是「复杂的 query 选择模块是收益来源」。这个区别直接对应你仓库的动态 query / 多尺度假设检验设计（先分 how many 与 which 两个变量）。

---

### B-3 解码器是否需要多尺度特征（条件矛盾）

**一方：多尺度特征在解码器里持续有效（N74 Mask DINO, item 328, Feng Li 2023, arXiv:2206.02777）**

- Table 10（COCO，50 epoch，box / mask AP）：single scale(1/8) 45.8 / 45.1；3 scales 50.5 / 45.8；4 scales 50.5 / 46.0。检测 box AP +4.7。
- 原句：「using more feature scales in the decoder consistently improves the performance」。
- 背景句提到「Mask2Former ... using more feature scales in the Transformer decoder layers does not improve the segmentation performance」，但 Mask2Former 不在本库。

**一方：最高分辨率特征不该丢（N16 ReDHF, item 212, Zehao Wang 2026, arXiv:2611.07994）**

- 摘要原句：「DETR-like detectors often discard [the highest-resolution feature] due to its large computational cost, while directly reintroducing this feature also brings dense background noise.」
- 最佳 ReDHF 变体相对基线：+1.4 AP（AI-TOD-v2）、+1.6 AP（VisDrone）、+1.5 AP（SODA-D），tiny/small 增益最明显；VisDrone 40.6% AP、SODA-D 38.7% AP（题述见原文摘要与正文）。

**另一方：解码器多尺度可移除（N67 DETR Does Not Need Multi-Scale or Locality Design, item 314, Lin 等 2023, ICCV2023, OpenAccess）**

- Table 5（COCO，Swin backbone，MIM 预训练前后）：
  - 多尺度解码器 (C3,C4,C5)→(P3,P4,P5)：无 MIM 49.6 / 有 MIM 51.1
  - 单尺度 P3：无 MIM 49.7 / 有 MIM 50.9；P4：有 MIM 51.0；P5：无 MIM 47.0 / 有 MIM 50.3
  - 单尺度 backbone C5→P4 有 MIM 50.9，C5→P5 有 MIM 50.2
- 原句：「Multi-scale feature maps for the decoder can be removed. By comparing the results between Table 5a and Table 5b, we found that using high-resolution feature maps can match or even surpass the performance of using multi-scale feature maps.」
- 补偿手段：BoxRPB（box-to-pixel relative position bias）相对 37.2 AP 的 plain DETR baseline 提升 +8.9 mAP；MIM 预训练「proves crucial for remedying dependencies on the multi-scale feature maps」；Swin-L + O365 达 63.9 mAP。

**判定与调和**：B。差异变量至少 3 个：① backbone 是否层次化（Swin 的 P3 已含浅层细节；ResNet/DETR 单尺度则损失大）；② 解码器算子（全局 cross-attention + BoxRPB + MIM vs deformable attention）；③ 目标尺寸分布（COCO 的中大目标 vs AI-TOD/VisDrone 的 tiny）。Mask DINO 的 +4.7 与 Plain DETR 的 0 差异并不矛盾——它们没有在同一 backbone、同一解码器算子、同一数据集上对照。**对你的项目**：这正是「加入浅层特征有效」必须分层（目标尺寸 × 类别粒度 × backbone）检验的直接理由。

---

### B-4 小目标瓶颈：高分辨率特征 vs 细粒度类别混淆（TT100K）

**一方：小目标靠分辨率（R31 QueryDet, item 45, C. Yang 等 2022, arXiv:2103.09136；N16 ReDHF；R35）**

- QueryDet 原句：「The most common and effective way to promote small object detection is to use high-resolution images or feature maps.」
- ReDHF：高分辨率特征复活 +1.4/+1.6/+1.5 AP（见 B-3）。

**另一方：同模型加 P2 高分辨率头无效甚至掉点，瓶颈是类别粒度（R37, item 51, J. Liu 等 2026, Sensors, DOI 10.3390/s26227097）**

- 原句：「... rather than feature resolution: on an identical YOLO26n, adding a P2 head to detect all 45 classes slightly lowers the mean average precision at an IoU threshold of 0.5 (mAP@0.5) from 73.1% to 72.7%, whereas merging the 45 classes into three semantic coarse categories (mandatory, prohibitory, warning) raises it to 89.7%.」
- Table 2 受控 2×2（3 seeds）：45 fine No P2 73.15±0.60（mAP@0.5）/ 54.30±0.52（mAP@0.5:0.95）；45 fine Yes P2 72.73±0.99 / 55.04±0.46；3 coarse No P2 88.72±0.26 / 62.35±0.21；3 coarse Yes P2 89.66±0.08 / 63.90±0.16。
- 注意：P2 对 mAP@0.5:0.95 是正增益（54.30→55.04），只对 mAP@0.5 是负增益——高分辨率头改善定位但不解决类别混淆。
- 级联：TT100K 45 类 89.5% mAP@0.5、68.5% mAP@0.5:0.95，比 YOLO26n 直接基线高 16.4 点，4.11M 参数、3.77 GFLOPs。

**判定与调和**：B。数据集类别粒度与混淆程度是隐藏变量；TT100K 的 45 类交通标志互相细粒度相似，而 COCO/VisDrone 的 tiny 目标类别语义更可分。结论不是「P2 没用」而是「P2 的收益取决于收益瓶颈是定位还是分类」。这也支持 R35 的「分辨率杠杆优于放大模型」的边界（不同指标、不同任务）。

---

### B-5 解码器自注意力（SA）的作用

**一方：SA 必不可少（N35 DS-Det, item 250, Guiping Cao 2025, arXiv:2507.19807）**

- 原句：「Removing SA causes a 4.9% AP drop, but only a 0.6% average recall (AR) decrease. It suggests that SA significantly reduces false positives.」
- Table 2（DINO, ResNet-50, COCO 12 epoch）：SA ✓ fixed 49.0 AP / 72.7 AR；SA ✗ fixed 44.1（-4.9）/ 72.1（-0.6）。
- Binary flexible 46.8 → Binary-NMS 47.5：作者称 SA 增益与 NMS 相当。
- 也观察到同一 baseline 下 query 数变化对 SA 需求的影响（fixquery 12 50.2 等）。

**另一方：解码器 MHSA 消融影响极小，甚至分类略升（N51 Knife, item 282, Nils Hütten 2025, arXiv:2507.21723）**

- 原句：「Contrary to our hypothesis, ablating the decoder MHSA had minimal impact on regression and even slightly improved classification at higher ablation levels.」
- 原句：「potential for parameter reduction and inference speed up by directly feeding QEs into the MHCA layer」（见原文讨论：按比例消融 Q/K/V 投影）。
- 量化：DINO 的 QE 稀疏度 58% vs DETR/DDETR ≈4%；完全消融 static content queries 仍 +0.03 mgIoU / +1.15 F1（不是掉点）。

**第三方：SA 也有代价（N02 Dual-R-DETR, item 184, Ye Zhang 2026, arXiv:2512.13876）**

- 对称 SA 会让多个 query 竞争同一目标；Deformable-DETR++ R50 baseline 46.8 mAP；只加 suppressor（抑制同目标 query 间交互）47.8（+1.0）；只加 delegator 47.2（+0.4）；两者 48.1（+1.3）。

**判定与调和**：B。消融粒度不同（权重按比例置零 vs 整模块移除）；模型不同（DINO vs 通用 DETR 系）；训练设置不同。SA 同时承担去重（DS-Det/DS-Det-lite）与制造竞争（Dual-R-DETR）两种作用，结论取决于模型是否需要跨 query 去重。

---

### B-6 编码器 token 稀疏化

**一方：只更新 10% token 也能超基线（R23 Sparse DETR, item 37, Roh 等 2022, arXiv:2111.14330）**

- 原句：「In our preliminary experiment, we observe that the detection performance hardly deteriorates even if only a part of the encoder token is updated.」
- 原句：「We validate that Sparse DETR achieves better performance than Deformable DETR even with only 10% encoder tokens on the COCO dataset. Albeit only the encoder tokens are sparsified, the total computation cost decreases by 38% and the frames per second (FPS) increases by 42% compared to Deformable DETR.」

**另一方：同一稀疏化加在可学习 query 模型上掉点（N65 Focus-DETR, item 310, Dehua Zheng 2023, arXiv:2307.12612）**

- 原句：「sparse DETR will cause significant performance degradation when using learnable queries」。
- Table 3（COCO）：DINO 36ep 50.9 → +Sparse DETR(α=0.3) 48.2（-2.7）；DN-Deformable-DETR 48.6 → 47.4（-1.2）；Deformable-DETR(learnable) 45.4 → 43.5（-1.9，表 3 与表 1）。
- Table 1：DINO 279 GFLOPs → +Sparse 152 → +Focus 154；DINO 50.9 → +Sparse 48.2 → +Focus 50.4。

**判定与调和**：B。变量是模型类型（可学习 query / 强模型）与选择模块的相关性（Table 3 给出 DAM 与保留前景的相关性：DN 0.5176 vs DINO 0.5784 等）；不能把 Sparse DETR 在 Deformable-DETR（one-stage）上的结论外推到 DINO 类。

---

### C-7 DETR 慢收敛的「主要原因」——五种归因并立

| 论文 | 归因（原句/原文） | 代表数字 |
|---|---|---|
| N90 TSP（item 360, Zhiqing Sun 2020, arXiv:2011.10881） | 「the cross-attention module ... is mainly responsible for the slow convergence」 | 去掉 cross-attention 的 encoder-only DETR 小目标明显改善、大目标次优；TSP-FCOS/TSP-RCNN 收敛更快且更优 |
| S01 Conditional DETR（item 362, Depu Meng 2021, arXiv:2108.06152） | cross-attention「relies highly on the content embeddings ... increases the need for high-quality content embeddings and thus the training difficulty」 | 原论文称收敛快 6.7×（R50/R101）/ 10×（DC5），R50 50ep 40.9 AP |
| S02 DAB-DETR（item 364, Shilong Liu 2022, arXiv:2201.12329） | 「DETR uses the learnable queries for all the layers without any adaptation, which accounts for its slow training convergence」 | 50ep R50-DC5 45.7 AP |
| S03 DN-DETR（item 366, Feng Li 2022, arXiv:2203.01305） | 「the slow convergence results from the instability of bipartite graph matching which causes inconsistent optimization goals in early training stages」 | query denoising |
| S05 Group DETR（item 370）/ S06 H-DETR（item 372）/ S07 Co-DETR（item 374） | 一对一匹配正样本过少：「few queries assigned as positive samples ... significantly reduces training efficacy of positive samples」 | 一组多对一/混合/辅助头 |
| S12 Efficient DETR（item 384, Zhuyu Yao 2021, arXiv:2104.01318） | 「the random initialization of object containers, which include object queries and reference points, is mainly responsible for the requirement of multiple iterations」 | 3 encoder + 1 decoder 达 44.2 AP（COCO R50，36ep）；Table 1：3enc+3dec 41.5 / 3enc+1dec 32.2 / 1enc+3dec 39.8 |

**判定**：C。这些归因互不排斥（都可以同时成立），但每篇的「mainly responsible」都只在自家的消融/设置里成立，库内没有同设置的相互证伪。引用时只能写「一种归因」，不能写「已证实的主因」。

---

### B-8 分辨率方向：更低有时更好 vs 更高更划算

**一方：更低或更小的分辨率有时更好**

- R06 DRNet（item 21, M. Zhu 等 2021, arXiv:2106.02898）原句：「the predictor learns the smallest resolution that can retain and even exceed the original recognition accuracy for each image」。
- R08 AdaScale（item 23, Chin 等 2019, arXiv:1902.02910）原句：「re-scaling the image to a lower resolution will sometimes produce better accuracy」；ImageNet VID / mini YouTube-BoundingBoxes 上 +1.3 / +2.7 mAP，1.6× / 1.8× 加速。
- R14 SNIP（item 29, Singh & Davis 2018, CVPR）原句：「Contrary to the popular belief that deep neural networks can learn to cope with large variations in scale given enough training data, we show that SNIP offers significant improvements (3.5%)」。

**另一方：更高分辨率更划算（R35, item 49）**

- YOLOv10s@2048（128 GFLOPs）胜 YOLOv10m@1280（136 GFLOPs）+1.7 AP(val) / +1.6 AP(test-dev)；YOLO26s@2048 胜 YOLO26m@1280 +1.0 / +0.6（少 20% 算力）。
- 结论：「much of the benefit attributed to slicing is a resolution effect」。

**判定与调和**：B。任务不同（视频/通用检测 vs 航拍小目标）、目标视尺寸与训练分辨率不同；最优分辨率由物体在像素上的视尺寸和训练分布决定，不是单调方向。

---

### B-9 蒸馏：普适增益 vs 无效甚至掉点

**一方：蒸馏对 DETR 普适有效**

- N63 KD-DETR（item 306, Yu Wang 2024, arXiv:2211.08071）：DAB-DETR +5.2（R18）/ +3.6（R50）；Deformable DETR +3.6 / +3.8；DINO +4.4 / +2.6；在 Deformable 上超过 DETRDistill 1.7%。
- 但同一篇 Table 1 显示：基线 36.2；inconsistent distillation points 35.1（-1.1）；「Inconsistent distillation points are harmful for distillation」；Similar Foreground 37.2；Similar General 37.4。
- N79 DETRDistill（item 338, Jiahao Chang 2023, arXiv:2211.10156）原句：「consistently improves various DETRs by more than 2.0 mAP, even surpassing their teacher models.」

**另一方：logit mimicking / feature imitation 无效甚至掉点**

- S09 D-FINE（item 378, Yansong Peng 2025, arXiv:2410.13842）Table 5：baseline 53.0；Logit Mimicking 52.6（-0.4）；Feature Imitation 52.9（-0.1）；baseline+FDR 53.8；Localization Distill. 53.7；GO-LSD 54.5。正文原句：「traditional KD methods like Logit Mimicking and Feature Imitation have proven inefficient for detection tasks and can even cause performance drops」。
- N44 RT-DETRv4（item 268, Zijun Liao 2025, arXiv:2510.25257）Table 3（DEIM-L baseline 53.8）：只对齐 S3 53.7、S4 53.7、S5 53.8、S3+S4+S5 53.7、Hybrid 53.8，只有 AIFI 的 F5 对齐 +0.5（54.3）。Table 6（DEIM-M baseline 52.5）：MSE 52.7（+0.2）、Cosine Similarity 53.7（+1.2）。

**判定与调和**：B。「蒸馏」在两边指不同对象（跨容量 teacher→student + consistent points vs 同规模/跨头对齐/朴素 mimicking）；结果由损失（cosine vs MSE）、对齐位置（F5 only）、蒸馏点定义决定。不能引用「蒸馏有效」或「蒸馏无效」而不带条件。

---

### B/C-10 预训练：不必要 vs 关键

**一方：不必要（N13 Le-DETR, item 206, Jiannan Huang 2026, arXiv:2602.21010）**

- 原句：「strong performance without the need for complex and computationally expensive pretraining」；「saving about 80% images in pre-training stage」；只用 ImageNet1K + COCO2017。
- M/L/X：52.9 / 54.3 / 55.1 mAP（COCO Val2017）。
- 原文内部小矛盾：摘要写 4.45 / 5.01 / 6.68 ms（RTX4090），引言写 4.73 / 5.01 / 6.68 ms——同一篇两处延迟数字不一致，引用时须注明。

**另一方：预训练/自监督是关键**

- N67 Plain DETR：MIM 预训练「proves crucial for remedying dependencies on the multi-scale feature maps」；单尺度 backbone C5→P4 无 MIM 48.0 → 有 MIM 50.9（Table 5c）。
- N86 Group DETR v2（item 352, Qiang Chen 2022, arXiv:2211.03594）：IN-1K + O365 预训练，ViT-Huge 64.5 mAP（COCO test-dev，带 TTA）。
- N45 DEIMv2（item 270, Shihua Huang 2025, arXiv:2509.20787）：大模型用 DINOv3-pretrained/distilled backbone，是实时检测的重要增益来源。
- N44 RT-DETRv4：VFM 语义对齐（DINOv3-ViT-Base teacher，DEIM-L 53.8→54.3）。

**判定与调和**：B/C。目标不同：实时小模型在 IN-1K+COCO 预算内追平大预训练模型（Le-DETR），而「无强先验的 plain 架构」和「极限精度」场景依赖 MIM/O365/VFM。「预训练」含义也不同：监督 ImageNet vs MIM vs O365 vs VFM 蒸馏。

---

### B-11 半监督检测：Semi-DETR「全面 SOTA」 vs 第三方 k-shot 复现中 MixPL 总体更好

**一方（N73 Semi-DETR, item 326, Jiacheng Zhang 2023, arXiv:2307.08095）**

- 原句：「Extensive experimental results show that our Semi-DETR method outperforms all state-of-the-art methods by clear margins under various SSOD settings on both MS COCO and Pascal VOC benchmark datasets.」
- 全文未出现 MixPL 对比。

**另一方（N11 Practical Insights, item 202, Chaoxin Wang 2026, arXiv:2601.13380）**

- 采用 k-shot-per-class 协议，Table 5：COCO 1-shot MixPL 8.80 vs Semi-DETR 6.00；COCO 150-shot Semi-DETR 42.20 vs MixPL 41.60；VOC 150-shot MixPL 63.10 vs Semi-DETR 55.90；Beetle 150-shot MixPL 71.10 vs Semi-DETR 65.10。
- 结论是大体 MixPL 更好、Semi-DETR 紧随其后且偶尔反超；另给出 Consistent-Teacher 精度较低但延迟约 9.8 ms vs 37.2/43 ms。

**判定与调和**：B。协议（标准 COCO 百分比标签划分 vs 每类 k-shot 平衡子集）、评价指标、是否公平调参都不同；属第三方复现差异而非同设置矛盾。含义：「某方法 SOTA」不可外推到少样本数据制。

---

### B-12 置信度校准是否伤 mAP

**一方：校准可以保检测精度**

- N23（item 226, Zhi Qin Tan 2026, arXiv:2605.24722）：「achieves an improvement in the mean calibration metric by 4.0−11.5 in the experimental setups evaluated, while preserving detection accuracy」。
- S29 On Calibration of Modern Neural Networks（item 418, Chuan Guo 2017, arXiv:1706.04599）：温度缩放是单调变换、不改 argmax，分类精度不变。

**另一方：置信度映射会显著伤检测 mAP（R44, item 58, Gilg 等 2023, WACV）**

- Table 1（CenterNet Hourglass, COCO，60:40 划分）：未校准 40.10 mAP / 58.82 mAP50；条件直方图分箱（7 bins）35.71（−4.39）/ 53.25（−5.57）。
- 原句：「This result seems to contradict our initial reasoning and formal proof.」
- + Linear Interpolation 37.54（−2.56）；+ Added Bounds 37.79（−2.31）——仍是损失。

**判定与调和**：B。关键在映射是否保序：检测 AP 依赖置信度排序，带平坦区/等距分箱破坏细粒度排序（平票、跳变）就会掉 AP；单调映射（温度缩放）或按排序敏感的校准方法可以保留 AP。与多尺度融合无关，但对「先校准再拿来算增益」的实验设计有警示。

---

## 3. 已排除的 6 组伪矛盾

1. **DEIMv2 说 FGL/DDF 损失对超轻模型掉点 vs D-FINE 用 GO-LSD 增益**：原句「applying FGL and DDF losses to ultra-lightweight models degrades performance」；D-FINE 最小模型 10.2M，DEIMv2 只在 Pico/Femto/Atto（1.5M/1.0M/0.49M）去掉该损失、Nano（3.6M）及以上保留——不是同尺度对照。
2. **Mask DINO 文内称 Mask2Former「多尺度对分割无增益」**：Mask2Former 不在本库，且为二手引用（且其结论与 Table 10 并不直接冲突——检测 vs 分割、不同架构）。
3. **RT-DETR（item 34, R20）「DETRs beat YOLOs」 vs YOLOv10（item 400, S20）、LW-DETR（item 300, N60）、YOLOv12、Le-DETR 的实时排名**：年份、硬件、延迟测量方式（T4 等）、NMS 设置不同，不是同一实验。
4. **CLoCKDistill（item 244, N32）称「contrary to assumption encoder memory retains spatial coherence」**：针对的是领域「普遍认知/假设」，不是库内某篇论文的实验结论。
5. **Box Size Bias 的「seems to contradict our initial reasoning」**：同文内部对初始推导的修正，不是跨论文矛盾。
6. **Oriented Semi-DETR（item 230, N25）指出 Semi-DETR 损失有歧义/公式矛盾**：是方法纠错与公式澄清，不是实验结论相反。

---

## 4. 对你仓库研究假设的意义（对齐 `AGENTS.md` 与 `experiments/README.md`）

`AGENTS.md` 第 7 条写明：「多尺度融合仍是假设。分别检验『加入浅层特征有效』和『动态权重优于固定融合』，并允许两项都被否定。」

库内文献对这两项的作用是：

1. **「加入浅层特征有效」不是无条件成立。**
   - 支持方（Mask DINO +4.7 AP、ReDHF +1.4~+1.6、QueryDet、R35 分辨率杠杆）与反方（Plain DETR 单尺度 P3 与三尺度持平；TT100K 加 P2 头 73.1→72.7）之间的控制变量是 **backbone 层次性、解码器算子、数据集目标尺寸/类别粒度**。你要检验这条假设，必须把它写成「在什么 backbone、什么目标尺寸分布、什么类别粒度下浅层特征有效」，而不是单一 mAP 差值。
   - 特别是：TT100K 的结果说明**当瓶颈是细粒度类间混淆时，高分辨率特征不解决它**；这时应报告 AP@0.5 与 AP@0.5:0.95 两个口径（其表里 P2 对后者是正增益）。

2. **「动态权重优于固定融合」在库内没有同等条件下的直接证据。**
   - 检索到的融合相关文献只有 ASFF（R15, item 30, S. Liu 等 2019, arXiv:1911.09516）等「自适应空间融合有效」的正面报告；没有一篇在相同数据、相同训练预算下给出「固定融合优于动态权重」或「动态权重无增益」的对照。
   - 因此这条假设**不能被文献预先判定**，必须按你的仓库流程做 factorial：原版 vs 固定融合 vs 共享标量 vs 动态权重，等预算、分种子、按 sizes 分桶报告。

3. **动态 query 的 A-2 冲突给实验设计一个直接教训。** 先把「多少」（预算 K(x)）和「哪些」（Selection 模块）拆开做 2×2，再谈「选择模块是否值得」。否则两种效应会混在 AP 差里。

4. **切片/放大/动态分辨率（A-1）同理。** 你的动态分辨率类假设必须对照 matched-resolution / matched-compute 的单次前向；对照低分辨率整图不算。

5. **预训练与蒸馏（B-10、B-9）的结论是条件性的。** 你的实验若用 ImageNet/COCO 之外的预训练，需要在计划里声明预训练对象（监督、MIM、O365、VFM），否则跨论文比较无效。

6. **收敛速度归因（C-7）只能作为设计选项，不能当定论。** 你的训练计划若要引「为什么需要更长训练」，必须自己消融（例如是否加 one-to-many 辅助头），不能引某一篇的主因。

---

## 5. 建议的三个先行验证实验（事前判据，按仓库 ledger 流程登记）

> 以下只是假设检验设计，不是已跑结果；按 `experiments/README.md`：先提交计划与代码、唯一改动、数据版本与分组、种子、指标、判据、预算、停止条件、以及什么结果会推翻假设。

**E1｜切片/分辨率：单次高分辨率 vs 切片融合（VisDrone）**

- 设置：同一 detector（如 YOLOv10s 与 YOLO26s），同一数据划分与训练预算；四个臂：{单次 1280, 单次 2048, 1280+切片+box fusion, 2048+SAHI/SCAHI}；延迟与 GFLOPs 同测。
- 指标：AP / AP50 整体 + 按目标尺寸分桶（AP_t/AP_s/AP_m）+ 延迟。
- 事前判据：若单次 2048 在整体 AP 上 ≥ 1280+切片 ≥ 1.0 AP，且 2048 的延迟 < 相邻切片臂，则判定「该数据集/该 detector 下切片收益可被分辨率替代」；若 1280+切片 ≥ 单次 2048 超 1.0 AP，则切片有独立机制。
- 推翻条件：在 1280 无法训练（显存/时间）的设置下本实验不回答「2048 是否可承担」——预算不足即记 inconclusive。

**E2｜浅层特征 x 多尺度解码器 x 目标尺寸（COCO + AI-TOD-v2/VisDrone）**

- 设置：在一个 backbone 上做三臂：单尺度 P3、单尺度 P5、多尺度 P3–P5；跨两个数据集（COCO 通用目标 vs 航拍 tiny）；可选加 MIM 预训练开关与 BoxRPB/可变形两种解码器算子。
- 指标：AP、AP_s/AP_m/AP_l、分桶 AP@0.5 与 AP@0.5:0.95（避免 TT100K 那类口径混淆）。
- 事前判据：若「单尺度 P3 vs 多尺度」在 COCO 上差距 ≤0.5 AP 而在 AI-TOD-v2 上差距 ≥2 AP，则「浅层/多尺度收益随目标尺寸增大」成立；若两边都无差距，则浅层假设在该 backbone 下被否定。
- 推翻条件：训练不收敛或调参预算不等价，记 invalid 而非 no_gain。

**E3｜动态 query：预算 vs 选择（AI-TOD-v2 / VisDrone 2×2 对照）**

- 设置：{固定 K ∈ {300, 600}} × {confidence Top-K, DDQ-style 空间选择}，以及 {density budget K(x) + Top-K(x)}；同 backbone、同训练预算、同 FPS 测法（T4/本机一致）。
- 指标：AP 整体、AP_vt/AP_t、稠密/稀疏子集 AP、FPS、平均 query 数。
- 事前判据：若「固定 K=600」与「dynamic budget」总 AP 差 ≤0.3 且稠密子集差 ≤1.0，则「预算解释」成立、复杂选择模块无独立贡献；若固定 K 在稠密子集掉 ≥2 AP 且稀疏子集不换回，则「预算」必要但不充分。
- 推翻条件：不同训练种子方差 > 差值时记 inconclusive。

**E4（若多尺度融合假设要先跑）｜固定融合 vs 动态权重**

- 基线：原版 detector；三臂：固定 concat/加权融合、共享标量权重、输入条件动态权重（如 SE/空间注意力式）；等数据、等训练与调参预算、≥3 种子。
- 指标：mAP、AP_s/AP_m/AP_l、收敛速度、显存、延迟；事先声明判据（例如动态权重需在相同预算下 ≥ 固定融合 +0.5 AP 且延迟增加 ≤10% 才算「优于」）。
- 说明：这是你仓库「两项都被允许否定」的正式检验，文献里没有可替代它的对照。

---

## 6. 引用论文清单（编号 / Zotero itemID / 作者 年份 / 题名 / 链接）

| 编号 | itemID | 作者 年份 | 题名 | 链接 |
|---|---|---|---|---|
| R32 | 46 | Akyon 等 2022 | Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection | https://arxiv.org/abs/2202.06934 |
| R35 | 49 | Becker 等 2026 | When Does Sliced Inference Pay Off? Resolution, Tiling and Dense Fusion for Small Object Detection | https://arxiv.org/abs/2611.12657 |
| R34 | 48 | J. Chen 等 2026 | MRU-YOLO: Marginal-Utility-Guided Selective Local Re-Observation for Small-Object Detection in UAV Imagery | https://www.mdpi.com/2072-4292/18/16/2680 |
| R36 | 50 | C. Zhou 等 2026 | GRAIN: Shared-Budget Complementary Re-observation for Object Detection | https://arxiv.org/abs/2611.30770 |
| R33 | 47 | Meethal 等 2023 | Cascaded Zoom-in Detector for High Resolution Aerial Images | https://arxiv.org/abs/2303.08747 |
| R29 | 43 | Xu、Li、Wang 2023 | AdaZoom: Towards Scale-Aware Large Scene Object Detection | https://doi.org/10.1109/TMM.2022.3178871 |
| R24 | 38 | Y.-X. Huang 等 2024 | DQ-DETR: DETR with Dynamic Query for Tiny Object Detection | https://arxiv.org/abs/2404.03507 |
| R52 | 66 | S. Wang & W. Yang 2026 | DG-DETR: Density-guided dynamic query detection transformer for efficient tiny object detection | https://doi.org/10.1016/j.imavis.2026.106190 |
| R53 | 67 | Y. Zhang 等 2026 | Dynamic Query as Budgeting for Tiny Object Detection | https://arxiv.org/abs/2610.33430 |
| N46 | 272 | Marius Dähling 2025 | CrowdQuery: Density-Guided Query Module for Enhanced 2D and 3D Detection in Crowded Scenes | https://arxiv.org/abs/2509.08738 |
| N74 | 328 | Feng Li 2023 | Mask DINO: Towards A Unified Transformer-based Framework for Object Detection and Segmentation | https://arxiv.org/abs/2206.02777 |
| N16 | 212 | Zehao Wang 2026 | Reviving the Discarded High-Resolution Feature for Transformer-Based Tiny Object Detection | https://arxiv.org/abs/2611.07994 |
| N67 | 314 | Lin 等 2023 | DETR Does Not Need Multi-Scale or Locality Design | https://openaccess.thecvf.com/content/ICCV2023/papers/Lin_DETR_Does_Not_Need_Multi-Scale_or_Locality_Design_ICCV_2023_paper.pdf |
| R37 | 51 | J. Liu 等 2026 | A Coarse-to-Fine Cascade for Fine-Grained Small-Object Traffic Sign Detection: Revisiting the Category-Granularity Bottleneck | https://www.mdpi.com/1424-8220/26/22/7097 |
| R31 | 45 | C. Yang 等 2022 | QueryDet: Cascaded Sparse Query for Accelerating High-Resolution Small Object Detection | https://arxiv.org/abs/2103.09136 |
| N35 | 250 | Guiping Cao 2025 | DS-Det: Single-Query Paradigm and Attention Disentangled Learning for Flexible Object Detection | https://arxiv.org/abs/2507.19807 |
| N51 | 282 | Nils Hütten 2025 | Detection Transformers Under the Knife: A Neuroscience-Inspired Approach to Ablations | https://arxiv.org/abs/2507.21723 |
| N02 | 184 | Ye Zhang 2026 | Dual-R-DETR: Resolving Query Competition with Pairwise Routing in Transformer Decoders | https://arxiv.org/abs/2512.13876 |
| R23 | 37 | Roh 等 2022 | Sparse DETR: Efficient End-to-End Object Detection with Learnable Sparsity | https://arxiv.org/abs/2111.14330 |
| N65 | 310 | Dehua Zheng 2023 | Less is More: Focus Attention for Efficient DETR | https://arxiv.org/abs/2307.12612 |
| N90 | 360 | Zhiqing Sun 2020 | Rethinking Transformer-based Set Prediction for Object Detection | https://arxiv.org/abs/2011.10881 |
| S01 | 362 | Depu Meng 2021 | Conditional DETR for Fast Training Convergence | https://arxiv.org/abs/2108.06152 |
| S02 | 364 | Shilong Liu 2022 | DAB-DETR: Dynamic Anchor Boxes are Better Queries for DETR | https://arxiv.org/abs/2201.12329 |
| S03 | 366 | Feng Li 2022 | DN-DETR: Accelerate DETR Training by Introducing Query DeNoising | https://arxiv.org/abs/2203.01305 |
| S05 | 370 | Qiang Chen 2023 | Group DETR: Fast DETR Training with Group-Wise One-to-Many Assignment | https://arxiv.org/abs/2207.13085 |
| S06 | 372 | Ding Jia 2023 | DETRs with Hybrid Matching | https://arxiv.org/abs/2207.13080 |
| S07 | 374 | Zhuofan Zong 2023 | DETRs with Collaborative Hybrid Assignments Training | https://arxiv.org/abs/2211.12860 |
| S12 | 384 | Zhuyu Yao 2021 | Efficient DETR: Improving End-to-End Object Detector with Dense Prior | https://arxiv.org/abs/2104.01318 |
| R06 | 21 | M. Zhu 等 2021 | Dynamic Resolution Network | https://arxiv.org/abs/2106.02898 |
| R08 | 23 | Chin 等 2019 | AdaScale: Towards Real-time Video Object Detection Using Adaptive Scaling | https://arxiv.org/abs/1902.02910 |
| R14 | 29 | Singh & Davis 2018 | An Analysis of Scale Invariance in Object Detection – SNIP | https://openaccess.thecvf.com/content_cvpr_2018/CameraReady/0552.pdf |
| N63 | 306 | Yu Wang 2024 | KD-DETR: Knowledge Distillation for Detection Transformer with Consistent Distillation Points Sampling | https://arxiv.org/abs/2211.08071 |
| N79 | 338 | Jiahao Chang 2023 | DETRDistill: A Universal Knowledge Distillation Framework for DETR-families | https://arxiv.org/abs/2211.10156 |
| S09 | 378 | Yansong Peng 2025 | D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement | https://arxiv.org/abs/2410.13842 |
| N44 | 268 | Zijun Liao 2025 | RT-DETRv4: Painlessly Furthering Real-Time Object Detection with Vision Foundation Models | https://arxiv.org/abs/2510.25257 |
| N13 | 206 | Jiannan Huang 2026 | Le-DETR: Revisiting Real-Time Detection Transformer with Efficient Encoder Design | https://arxiv.org/abs/2602.21010 |
| N86 | 352 | Qiang Chen 2022 | Group DETR v2: Strong Object Detector with Encoder-Decoder Pretraining | https://arxiv.org/abs/2211.03594 |
| N45 | 270 | Shihua Huang 2025 | Real-Time Object Detection Meets DINOv3 | https://arxiv.org/abs/2509.20787 |
| N73 | 326 | Jiacheng Zhang 2023 | Semi-DETR: Semi-Supervised Object Detection with Detection Transformers | https://arxiv.org/abs/2307.08095 |
| N11 | 202 | Chaoxin Wang 2026 | Practical Insights into Semi-Supervised Object Detection Approaches | https://arxiv.org/abs/2601.13380 |
| R44 | 58 | Gilg 等 2023 | The Box Size Confidence Bias Harms Your Object Detector | https://openaccess.thecvf.com/content/WACV2023/papers/Gilg_The_Box_Size_Confidence_Bias_Harms_Your_Object_Detector_WACV_2023_paper.pdf |
| N23 | 226 | Zhi Qin Tan 2026 | Calibrating Probabilistic Object Detectors with Annotator Disagreement | https://arxiv.org/abs/2605.24722 |
| S29 | 418 | Chuan Guo 2017 | On Calibration of Modern Neural Networks | https://arxiv.org/abs/1706.04599 |
| R15 | 30 | S. Liu 等 2019 | Learning Spatial Fusion for Single-Shot Object Detection（ASFF） | https://arxiv.org/abs/1911.09516 |
| R20 | 34 | Zhao 等 2024 | DETRs Beat YOLOs on Real-time Object Detection | https://arxiv.org/abs/2304.08069 |
| S20 | 400 | Ao Wang 2024 | YOLOv10: Real-Time End-to-End Object Detection | https://arxiv.org/abs/2405.14458 |
| N60 | 300 | Qiang Chen 2024 | LW-DETR: A Transformer Replacement to YOLO for Real-Time Detection | https://arxiv.org/abs/2406.03459 |

---

## 7. 局限与方法说明

- 结论均来自各论文 PDF 原文（Zotero 附件提取）；未重跑任何实验，也不对谁「正确」做裁判——冲突分级依据是控制变量是否被固定，而不是第三方复现。
- 检索基于正则 + 人工回读；不保证覆盖每篇论文中未被文字表述、只存在于附录数值表格里的冲突。
- 个别数字来自论文摘要或正文叙述（已核对原文），表格内多个 setting 的精确 epoch/backbone 未逐一重算；引用时以原表为准。
- Zotero 另有两个集合（小目标 56 篇子集、chaos）未纳入矛盾统计；4 篇在仓库书目标为「待补全文」（R22/R28/R51/R52）但已用 Zotero 全文分析。
- 本报告没有修改 `victorzhong0110/DETR` 仓库；文件只写入当前会话 workspace。

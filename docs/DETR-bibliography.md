# 一种改进的 DETR 目标检测算法 · 文献检索清单

2026-12-28 更新 · 共 176 条，按题名与可用的 arXiv 编号去重。

|范围|数量|检索状态|
|---|---:|---|
|[N01–N32](#n26)|32|2026 年新增候选|
|[N33–N51](#n25)|19|2025 年新增候选|
|[N52–N90](#older)|39|较早的关键工作和对照方法|
|[S01–S30](#prior)|30|上次建议补充，已逐条核对题名、第一作者及 arXiv 编号|
|[R01–R56](#original)|56|原库索引，沿用原记录，供查重|

**校图书馆检索**　优先用英文题名和首位作者姓氏。N、S 共 120 条及 R22、R28、R51、R52 已于 2026-12-28 全部取得（见 [papers/README.md](papers/README.md)）。原编号保留。

**全文 PDF**　已下载 176 / 176 篇，文件名与编号一一对应，见 [papers/README.md](papers/README.md)（含来源、页数与 SHA-256）。其中 8 篇（R01、R03、R04、R05、R22、R28、R51、R52）经学校图书馆 aTrust 代理或作者公开稿取得。

**版本**　有会议年份时按会议年排序，其余按 arXiv 首次提交年。† 表示录用或出版信息取自作者在 arXiv 的说明。仅标 arXiv 的记录按预印本列出，其中“索引”表示核到题名、作者与编号的检索记录。此类记录可能另有正式版。CVPR Findings 单独标注。收录范围以二维目标检测为主，包含可作为方法对照的邻近任务。此表为精选清单，未穷尽所有应用论文。

**易混题名**　S08 的早期题名为 *Align-DETR: Improving DETR with Simple IoU-aware BCE Loss*，按 BMVC 版本收录一次。N36 取 Mr. DETR 会议版，检索时留意后续扩展版 Mr. DETR++。N48 和 R52 虽同称 DG-DETR，分别研究域泛化和密度引导。S04 的 DINO 是检测器，N45 的 DINOv3 是视觉表征模型。

<a id="n26"></a>

## 2026 年新增

|编号|方向|英文题名|首位作者或姓氏|年份与出处|检索入口|
|---|---|---|---|---|---|
|N01|查询表示与交互|PaQ-DETR: Learning Pattern and Quality-Aware Dynamic Queries for Object Detection|Zhengjian Kang|† CVPR 2026|[2603.06917](https://arxiv.org/abs/2603.06917)|
|N02|查询表示与交互 · 旧名 Route-DETR|Dual-R-DETR: Resolving Query Competition with Pairwise Routing in Transformer Decoders|Ye Zhang|† ICME 2026|[2512.13876](https://arxiv.org/abs/2512.13876)|
|N03|尺度自适应匹配|SA-Matching DETR: A Lightweight Transformer Detector with Enhanced Scale Adaptive Matching|Yang|CVPR Findings 2026|[论文集](https://openaccess.thecvf.com/content/CVPR2026F/papers/Yang_SA-Matching_DETR_A_Lightweight_Transformer_Detector_with_Enhanced_Scale_Adaptive_CVPRF_2026_paper.pdf)|
|N04|开放词汇与大词表|OV-DEIM: Real-time DETR-Style Open-Vocabulary Object Detection with GridSynthetic Augmentation|Leilei Wang|2026 arXiv|[2603.07022](https://arxiv.org/abs/2603.07022)|
|N05|开放词汇与大词表|RT-DETR-World: Transferring Rich LLM Semantics to Real-Time Open-Vocabulary Detection|Yupeng Zhang|2026 arXiv 索引|[2610.09502](https://arxiv.org/abs/2610.09502)|
|N06|开放词汇与大词表|HDINO: A Concise and Efficient Open-Vocabulary Detector|Hao Zhang|2026 arXiv|[2603.02924](https://arxiv.org/abs/2603.02924)|
|N07|匹配、监督与收敛|Beyond Hungarian: Match-Free Supervision for End-to-End Object Detection|Shoumeng Qiu|2026 arXiv|[2603.08514](https://arxiv.org/abs/2603.08514)|
|N08|匹配、监督与收敛|Match One, Learn with Graph: One-to-Graph Query Collaboration with Backward Sharing for Object Detection|Wenxiao Fan|2026 arXiv 索引|[2609.26092](https://arxiv.org/abs/2609.26092)|
|N09|去重、排序与定位|MDS-DETR: DETR with Masked Duplicate Suppressor|Chanho Lee|2026 arXiv|[2605.23507](https://arxiv.org/abs/2605.23507)|
|N10|少标注与预训练|DExTeR: Weakly Semi-Supervised Object Detection with Class and Instance Experts for Medical Imaging|Adrien Meyer|2026 arXiv|[2601.13954](https://arxiv.org/abs/2601.13954)|
|N11|少标注与预训练|Practical Insights into Semi-Supervised Object Detection Approaches|Chaoxin Wang|2026 arXiv|[2601.13380](https://arxiv.org/abs/2601.13380)|
|N12|实时检测与架构 · RF-DETR|RF-DETR: Neural Architecture Search for Real-Time Detection Transformers|Isaac Robinson|† ICLR 2026|[2511.09554](https://arxiv.org/abs/2511.09554)|
|N13|实时检测与架构 · Le-DETR|Le-DETR: Revisiting Real-Time Detection Transformer with Efficient Encoder Design|Jiannan Huang|CVPR Findings 2026|[2602.21010](https://arxiv.org/abs/2602.21010) · [出处](https://openaccess.thecvf.com/content/CVPR2026F/papers/Huang_Revisiting_Real-Time_Detection_Transformer_with_Efficient_Encoder_Design_CVPRF_2026_paper.pdf)|
|N14|实时检测与架构|H2-DETR: Hierarchical Hybrid Vision Transformer for Real-Time Object Detection|Longfei Liu|2026 arXiv|[2612.14489](https://arxiv.org/abs/2612.14489)|
|N15|微小、密集与航拍目标|D³R-DETR: DETR with Dual-Domain Density Refinement for Tiny Object Detection in Aerial Images|Zixiao Wen|2026 arXiv|[2601.02747](https://arxiv.org/abs/2601.02747)|
|N16|微小、密集与航拍目标 · ReDHF|Reviving the Discarded High-Resolution Feature for Transformer-Based Tiny Object Detection|Zehao Wang|2026 arXiv 索引|[2611.07994](https://arxiv.org/abs/2611.07994)|
|N17|微小、密集与航拍目标|ORDR-DETR: Objectness-Guided Query Ranking and Detail Refinement for Fine-Grained Object Detection|Wentao Li|2026 † IEEE GRSL|[2611.40976](https://arxiv.org/abs/2611.40976)|
|N18|微小、密集与航拍目标|DAMoE-DETR: Adaptive Mixture-of-Experts Feature Transformation for Density-Heterogeneous Tiny Object Detection|Chao Dong|2026 arXiv 索引|[2612.18621](https://arxiv.org/abs/2612.18621)|
|N19|微小、密集与航拍目标|UAV-DETR: DETR for Anti-Drone Target Detection|Jun Yang|2026 arXiv|[2603.22841](https://arxiv.org/abs/2603.22841)|
|N20|微小、密集与航拍目标|CLSC DETR: Reliable Candidate Ranking via Cross Layer Geometric Support for UAV Small Object Detection|Junyan Lin|2026 arXiv 索引|[2608.21457](https://arxiv.org/abs/2608.21457)|
|N21|校准与不确定性|Rethinking Detection Calibration: A Coordinate and Direction Perspective|Juyong Lee|† ECCV 2026|[2607.29040](https://arxiv.org/abs/2607.29040)|
|N22|校准与不确定性|Localisation-Aware Uncertainty for Pretrained Object Detection|Charmaine Barker|2026 arXiv 索引|[2610.01409](https://arxiv.org/abs/2610.01409)|
|N23|校准与不确定性|Calibrating Probabilistic Object Detectors with Annotator Disagreement|Zhi Qin Tan|2026 arXiv|[2605.24722](https://arxiv.org/abs/2605.24722)|
|N24|旋转目标检测|RiO-DETR: DETR for Real-time Oriented Object Detection|Zhangchi Hu|† ECCV 2026|[2603.09411](https://arxiv.org/abs/2603.09411)|
|N25|旋转目标检测|Oriented Semi-DETR for Semi-Supervised Aerial Object Detection|Yuqiu Li|2026 arXiv 索引|[2611.21223](https://arxiv.org/abs/2611.21223)|
|N26|域迁移与增量学习|Better Matching, Less Forgetting: A Quality-Guided Matcher for Transformer-based Incremental Object Detection|Qirui Wu|† AAAI 2026|[2603.01524](https://arxiv.org/abs/2603.01524)|
|N27|域迁移与增量学习|Generalization Under Scrutiny: Cross-Domain Detection Progresses, Pitfalls, and Persistent Challenges|Saniya M.Deshmukh|2026 arXiv|[2604.08230](https://arxiv.org/abs/2604.08230)|
|N28|增量检测|EW-DETR: Evolving World Object Detection via Incremental Low-Rank DEtection TRansformer|Monga|CVPR 2026|[论文集](https://openaccess.thecvf.com/content/CVPR2026/papers/Monga_EW-DETR_Evolving_World_Object_Detection_via_Incremental_Low-Rank_DEtection_TRansformer_CVPR_2026_paper.pdf)|
|N29|蒸馏与量化|Enhanced Knowledge Distillation for Detection Transformer via Teacher Prediction Refinement|Yitong Xing|2026 arXiv 索引|[2609.19964](https://arxiv.org/abs/2609.19964)|
|N30|蒸馏与量化|TAED: Trajectory-Aligned Encoder--Decoder Distillation for Detection Transformers|Zilong He|2026 arXiv 索引|[2611.30326](https://arxiv.org/abs/2611.30326)|
|N31|蒸馏与量化|Enabling Fully Integer-Only Inference for Lightweight Detection Transformers|Thanh Cong Le|2026 arXiv 索引|[2607.24981](https://arxiv.org/abs/2607.24981)|
|N32|蒸馏与量化 · CLoCKDistill|CLoCKDistill: Consistent Location-and-Context-aware Knowledge Distillation for DETRs|Qizhen Lan|WACV 2026|[2502.10683](https://arxiv.org/abs/2502.10683) · [出处](https://openaccess.thecvf.com/content/WACV2026/papers/Lan_CLoCKDistill_Consistent_Location_and_Context_aware_Knowledge_Distillation_for_DETRs_WACV_2026_paper.pdf)|

<a id="n25"></a>

## 2025 年新增

|编号|方向|英文题名|首位作者或姓氏|年份与出处|检索入口|
|---|---|---|---|---|---|
|N33|半监督学习|STEP-DETR: Advancing DETR-based Semi-Supervised Object Detection with Super Teacher and Pseudo-Label Guided Text Queries|Shehzadi|ICCV 2025|[论文集](https://openaccess.thecvf.com/content/ICCV2025/papers/Shehzadi_STEP-DETR_Advancing_DETR-based_Semi-Supervised_Object_Detection_with_Super_Teacher_and_ICCV_2025_paper.pdf)|
|N34|查询表示与交互|LP-DETR: Layer-wise Progressive Relations for Object Detection|Zhengjian Kang|2025 arXiv|[2502.05147](https://arxiv.org/abs/2502.05147)|
|N35|查询表示与交互|DS-Det: Single-Query Paradigm and Attention Disentangled Learning for Flexible Object Detection|Guiping Cao|2025 arXiv|[2507.19807](https://arxiv.org/abs/2507.19807)|
|N36|多路监督|Mr. DETR: Instructive Multi-Route Training for Detection Transformers|Zhang|CVPR 2025|[论文集](https://openaccess.thecvf.com/content/CVPR2025/papers/Zhang_Mr._DETR_Instructive_Multi-Route_Training_for_Detection_Transformers_CVPR_2025_paper.pdf)|
|N37|开放词汇与大词表|Dynamic-DINO: Fine-Grained Mixture of Experts Tuning for Real-time Open-Vocabulary Object Detection|Yehao Lu|† ICCV 2025|[2507.17436](https://arxiv.org/abs/2507.17436)|
|N38|开放词汇与大词表|CQ-DINO: Mitigating Gradient Dilution via Category Queries for Vast Vocabulary Object Detection|Zhichao Sun|NeurIPS 2025|[2503.18430](https://arxiv.org/abs/2503.18430) · [出处](https://proceedings.neurips.cc/paper_files/paper/2025/hash/21168020249eccddcc1736ec79bd096f-Abstract-Conference.html)|
|N39|跨域泛化|Large Self-Supervised Models Bridge the Gap in Domain Adaptive Object Detection|Lavoie|CVPR 2025|[论文集](https://openaccess.thecvf.com/content/CVPR2025/papers/Lavoie_Large_Self-Supervised_Models_Bridge_the_Gap_in_Domain_Adaptive_Object_CVPR_2025_paper.pdf)|
|N40|匹配、监督与收敛|Fractional Correspondence Framework in Detection Transformer|Masoumeh Zareapoor|2025 arXiv|[2503.04107](https://arxiv.org/abs/2503.04107)|
|N41|去重、排序与定位|Dense Object Detection Based on De-homogenized Queries|Yueming Huang|2025 arXiv|[2502.07194](https://arxiv.org/abs/2502.07194)|
|N42|实时检测与架构 · DEIM|DEIM: DETR with Improved Matching for Fast Convergence|Shihua Huang|CVPR 2025|[2412.04234](https://arxiv.org/abs/2412.04234) · [出处](https://openaccess.thecvf.com/content/CVPR2025/papers/Huang_DEIM_DETR_with_Improved_Matching_for_Fast_Convergence_CVPR_2025_paper.pdf)|
|N43|实时检测与架构 · RT-DETRv3|RT-DETRv3: Real-time End-to-End Object Detection with Hierarchical Dense Positive Supervision|Shuo Wang|WACV 2025|[2409.08475](https://arxiv.org/abs/2409.08475) · [出处](https://openaccess.thecvf.com/content/WACV2025/papers/Wang_RT-DETRv3_Real-Time_End-to-End_Object_Detection_with_Hierarchical_Dense_Positive_Supervision_WACV_2025_paper.pdf)|
|N44|实时检测与架构 · RT-DETRv4|RT-DETRv4: Painlessly Furthering Real-Time Object Detection with Vision Foundation Models|Zijun Liao|2025 arXiv|[2510.25257](https://arxiv.org/abs/2510.25257)|
|N45|实时检测与架构 · DEIMv2|Real-Time Object Detection Meets DINOv3|Shihua Huang|2025 arXiv|[2509.20787](https://arxiv.org/abs/2509.20787)|
|N46|微小、密集与航拍目标|CrowdQuery: Density-Guided Query Module for Enhanced 2D and 3D Detection in Crowded Scenes|Marius Dähling|† IROS 2025|[2509.08738](https://arxiv.org/abs/2509.08738)|
|N47|校准与不确定性|An Uncertainty-aware DETR Enhancement Framework for Object Detection|Xingshu Chen|2025 arXiv|[2507.14855](https://arxiv.org/abs/2507.14855)|
|N48|域迁移与增量学习 · 领域泛化，与 R52 同名|DG-DETR: Toward Domain Generalized Detection Transformer|Seongmin Hwang|2025 † Pattern Recognition Letters|[2504.19574](https://arxiv.org/abs/2504.19574)|
|N49|域迁移与增量学习|RT-DATR: Real-time Unsupervised Domain Adaptive Detection Transformer with Adversarial Feature Alignment|Feng Lv|2025 arXiv|[2504.09196](https://arxiv.org/abs/2504.09196)|
|N50|域迁移与增量学习|Style-Adaptive Detection Transformer for Single-Source Domain Generalized Object Detection|Jianhong Han|2025 arXiv|[2504.20498](https://arxiv.org/abs/2504.20498)|
|N51|诊断、综述与基准|Detection Transformers Under the Knife: A Neuroscience-Inspired Approach to Ablations|Nils Hütten|2025 arXiv|[2507.21723](https://arxiv.org/abs/2507.21723)|

<a id="older"></a>

## 基础与专题补充

|编号|方向|英文题名|首位作者或姓氏|年份与出处|检索入口|
|---|---|---|---|---|---|
|N52|编码器与显著性|Salience DETR: Enhancing Detection Transformer with Hierarchical Salience Filtering Refinement|Xiuquan Hou|† CVPR 2024|[2403.16131](https://arxiv.org/abs/2403.16131)|
|N53|查询表示与交互|Relation DETR: Exploring Explicit Position Relation Prior for Object Detection|Xiuquan Hou|† ECCV 2024|[2407.11699](https://arxiv.org/abs/2407.11699)|
|N54|查询表示与交互|Enhancing DETRs Variants through Improved Content Query and Similar Query Aggregation|Yingying Zhang|2024 arXiv|[2405.03318](https://arxiv.org/abs/2405.03318)|
|N55|查询路由|QR-DETR : Query Routing for Detection Transformer|Senthivel|ACCV 2024|[论文集](https://openaccess.thecvf.com/content/ACCV2024/papers/Senthivel_QR-DETR__Query_Routing_for_Detection_Transformer_ACCV_2024_paper.pdf)|
|N56|混合监督|MS-DETR: Efficient DETR Training with Mixed Supervision|Zhao|CVPR 2024|[论文集](https://openaccess.thecvf.com/content/CVPR2024/papers/Zhao_MS-DETR_Efficient_DETR_Training_with_Mixed_Supervision_CVPR_2024_paper.pdf)|
|N57|开放词汇与大词表 · Grounding DINO|Grounding DINO: Marrying DINO with Grounded Pre-Training for Open-Set Object Detection|Shilong Liu|ECCV 2024|[2303.05499](https://arxiv.org/abs/2303.05499) · [出处](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/06319.pdf)|
|N58|开放词汇与大词表|Real-time Transformer-based Open-Vocabulary Detection with Efficient Fusion Head|Tiancheng Zhao|2024 arXiv|[2403.06892](https://arxiv.org/abs/2403.06892)|
|N59|匹配、监督与收敛|OD-DETR: Online Distillation for Stabilizing Training of Detection Transformer|Shengjian Wu|† IJCAI 2024|[2406.05791](https://arxiv.org/abs/2406.05791)|
|N60|实时检测与架构|LW-DETR: A Transformer Replacement to YOLO for Real-Time Detection|Qiang Chen|2024 arXiv|[2406.03459](https://arxiv.org/abs/2406.03459)|
|N61|语言条件检测|Language-conditioned Detection Transformer|Cho|CVPR 2024|[论文集](https://openaccess.thecvf.com/content/CVPR2024/papers/Cho_Language-conditioned_Detection_Transformer_CVPR_2024_paper.pdf)|
|N62|诊断、综述与基准|Evaluating the Adversarial Robustness of Detection Transformers|Amirhossein Nazeri|2024 arXiv|[2412.18718](https://arxiv.org/abs/2412.18718)|
|N63|蒸馏与量化|KD-DETR: Knowledge Distillation for Detection Transformer with Consistent Distillation Points Sampling|Yu Wang|† CVPR 2024|[2211.08071](https://arxiv.org/abs/2211.08071)|
|N64|蒸馏与量化|Knowledge Distillation via Query Selection for Detection Transformer|Yi Liu|2024 arXiv|[2409.06443](https://arxiv.org/abs/2409.06443)|
|N65|编码器与显著性 · Focus-DETR|Less is More: Focus Attention for Efficient DETR|Dehua Zheng|† ICCV 2023|[2307.12612](https://arxiv.org/abs/2307.12612)|
|N66|查询训练|Enhanced Training of Query-Based Object Detection via Selective Query Recollection|Chen|CVPR 2023|[论文集](https://openaccess.thecvf.com/content/CVPR2023/papers/Chen_Enhanced_Training_of_Query-Based_Object_Detection_via_Selective_Query_Recollection_CVPR_2023_paper.pdf)|
|N67|架构消融|DETR Does Not Need Multi-Scale or Locality Design|Lin|ICCV 2023|[论文集](https://openaccess.thecvf.com/content/ICCV2023/papers/Lin_DETR_Does_Not_Need_Multi-Scale_or_Locality_Design_ICCV_2023_paper.pdf)|
|N68|匹配、监督与收敛 · Stable Matching|Detection Transformer with Stable Matching|Shilong Liu|ICCV 2023|[2304.04742](https://arxiv.org/abs/2304.04742) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Liu_Detection_Transformer_with_Stable_Matching_ICCV_2023_paper.pdf)|
|N69|匹配、监督与收敛 · DDQ|Dense Distinct Query for End-to-End Object Detection|Shilong Zhang|2023 arXiv|[2303.12776](https://arxiv.org/abs/2303.12776)|
|N70|去重、排序与定位|Rank-DETR for High Quality Object Detection|Yifan Pu|† NeurIPS 2023|[2310.08854](https://arxiv.org/abs/2310.08854)|
|N71|去重、排序与定位|Decoupled DETR: Spatially Disentangling Localization and Classification for Improved End-to-End Object Detection|Manyuan Zhang|† ICCV 2023|[2310.15955](https://arxiv.org/abs/2310.15955)|
|N72|去重、排序与定位|Enhancing Your Trained DETRs with Box Refinement|Yiqun Chen|2023 arXiv|[2307.11828](https://arxiv.org/abs/2307.11828)|
|N73|少标注与预训练|Semi-DETR: Semi-Supervised Object Detection with Detection Transformers|Jiacheng Zhang|† CVPR 2023|[2307.08095](https://arxiv.org/abs/2307.08095)|
|N74|相邻检测范式与分割|Mask DINO: Towards A Unified Transformer-based Framework for Object Detection and Segmentation|Feng Li|CVPR 2023|[2206.02777](https://arxiv.org/abs/2206.02777) · [出处](https://openaccess.thecvf.com/content/CVPR2023/papers/Li_Mask_DINO_Towards_a_Unified_Transformer-Based_Framework_for_Object_Detection_CVPR_2023_paper.pdf)|
|N75|旋转目标检测|D2Q-DETR: Decoupling and Dynamic Queries for Oriented Object Detection with Transformers|Qiang Zhou|2023 arXiv|[2303.00542](https://arxiv.org/abs/2303.00542)|
|N76|域迁移与增量学习|DETR with Additional Global Aggregation for Cross-domain Weakly Supervised Object Detection|Zongheng Tang|† CVPR 2023|[2304.07082](https://arxiv.org/abs/2304.07082)|
|N77|诊断、综述与基准|Object Detection with Transformers: A Review|Tahira Shehzadi|2023 arXiv|[2306.04670](https://arxiv.org/abs/2306.04670)|
|N78|诊断、综述与基准|detrex: Benchmarking Detection Transformers|Tianhe Ren|2023 arXiv|[2306.07265](https://arxiv.org/abs/2306.07265)|
|N79|蒸馏与量化 · DETRDistill|DETRDistill: A Universal Knowledge Distillation Framework for DETR-families|Jiahao Chang|ICCV 2023|[2211.10156](https://arxiv.org/abs/2211.10156)|
|N80|蒸馏与量化 · Q-DETR|Q-DETR: An Efficient Low-Bit Quantized Detection Transformer|Sheng Xu|CVPR 2023|[2304.00253](https://arxiv.org/abs/2304.00253)|
|N81|查询表示与交互|Conditional DETR V2: Efficient Detection Transformer with Box Queries|Xiaokang Chen|2022 arXiv|[2207.08914](https://arxiv.org/abs/2207.08914)|
|N82|开放词汇与大词表|Open-Vocabulary DETR with Conditional Matching|Yuhang Zang|† ECCV 2022|[2203.11876](https://arxiv.org/abs/2203.11876)|
|N83|匹配、监督与收敛 · SAM-DETR|Accelerating DETR Convergence via Semantic-Aligned Matching|Gongjie Zhang|2022 arXiv|[2203.06883](https://arxiv.org/abs/2203.06883)|
|N84|少标注与预训练|Towards Data-Efficient Detection Transformers|Wen Wang|† ECCV 2022|[2203.09507](https://arxiv.org/abs/2203.09507)|
|N85|少标注与预训练 · DETReg|DETReg: Unsupervised Pretraining with Region Priors for Object Detection|Amir Bar|CVPR 2022|[2106.04550](https://arxiv.org/abs/2106.04550) · [出处](https://openaccess.thecvf.com/content/CVPR2022/papers/Bar_DETReg_Unsupervised_Pretraining_With_Region_Priors_for_Object_Detection_CVPR_2022_paper.pdf)|
|N86|少标注与预训练|Group DETR v2: Strong Object Detector with Encoder-Decoder Pretraining|Qiang Chen|2022 arXiv|[2211.03594](https://arxiv.org/abs/2211.03594)|
|N87|相邻检测范式与分割|Pix2seq: A Language Modeling Framework for Object Detection|Ting Chen|† ICLR 2022|[2109.10852](https://arxiv.org/abs/2109.10852)|
|N88|蒸馏与量化|D³ETR: Decoder Distillation for Detection Transformer|Xiaokang Chen|2022 arXiv|[2211.09768](https://arxiv.org/abs/2211.09768)|
|N89|少标注与预训练|UP-DETR: Unsupervised Pre-training for Object Detection with Transformers|Zhigang Dai|† CVPR 2021|[2011.09094](https://arxiv.org/abs/2011.09094)|
|N90|匹配、监督与收敛 · TSP|Rethinking Transformer-based Set Prediction for Object Detection|Zhiqing Sun|2020 arXiv|[2011.10881](https://arxiv.org/abs/2011.10881)|

<a id="prior"></a>

## 上轮 30 篇核对表

|编号|方向|英文题名|首位作者或姓氏|年份与出处|检索入口|
|---|---|---|---|---|---|
|S01|查询 · Conditional-DETR|Conditional DETR for Fast Training Convergence|Depu Meng|ICCV 2021|[2108.06152](https://arxiv.org/abs/2108.06152)|
|S02|查询 · DAB-DETR|DAB-DETR: Dynamic Anchor Boxes are Better Queries for DETR|Shilong Liu|† ICLR 2022|[2201.12329](https://arxiv.org/abs/2201.12329)|
|S03|去噪 · DN-DETR|DN-DETR: Accelerate DETR Training by Introducing Query DeNoising|Feng Li|CVPR 2022|[2203.01305](https://arxiv.org/abs/2203.01305)|
|S04|去噪与查询 · DINO|DINO: DETR with Improved DeNoising Anchor Boxes for End-to-End Object Detection|Hao Zhang|ICLR 2023|[2203.03605](https://arxiv.org/abs/2203.03605) · [出处](https://dblp.org/rec/conf/iclr/0097LL000NS23.html)|
|S05|分组匹配 · Group-DETR|Group DETR: Fast DETR Training with Group-Wise One-to-Many Assignment|Qiang Chen|ICCV 2023|[2207.13085](https://arxiv.org/abs/2207.13085) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Chen_Group_DETR_Fast_DETR_Training_with_Group-Wise_One-to-Many_Assignment_ICCV_2023_paper.pdf)|
|S06|混合匹配 · H-DETR|DETRs with Hybrid Matching|Ding Jia|CVPR 2023|[2207.13080](https://arxiv.org/abs/2207.13080) · [出处](https://openaccess.thecvf.com/content/CVPR2023/papers/Jia_DETRs_With_Hybrid_Matching_CVPR_2023_paper.pdf)|
|S07|协同监督 · Co-DETR|DETRs with Collaborative Hybrid Assignments Training|Zhuofan Zong|ICCV 2023|[2211.12860](https://arxiv.org/abs/2211.12860) · [出处](https://openaccess.thecvf.com/content/ICCV2023/papers/Zong_DETRs_with_Collaborative_Hybrid_Assignments_Training_ICCV_2023_paper.pdf)|
|S08|分类与定位 · Align-DETR|Align-DETR: Enhancing End-to-end Object Detection with Aligned Loss|Zhi Cai|BMVC 2024|[2304.07527](https://arxiv.org/abs/2304.07527) · [出处](https://bmvc2024.org/proceedings/211/)|
|S09|分布回归 · D-FINE|D-FINE: Redefine Regression Task in DETRs as Fine-grained Distribution Refinement|Yansong Peng|ICLR 2025|[2410.13842](https://arxiv.org/abs/2410.13842) · [出处](https://openreview.net/forum?id=MFZjrTFE7h)|
|S10|通用评测 · COCO|Microsoft COCO: Common Objects in Context|Tsung-Yi Lin|ECCV 2014|[1405.0312](https://arxiv.org/abs/1405.0312)|
|S11|锚点查询 · Anchor-DETR|Anchor DETR: Query Design for Transformer-Based Object Detection|Yingming Wang|† AAAI 2022|[2109.07107](https://arxiv.org/abs/2109.07107)|
|S12|密集先验 · Efficient-DETR|Efficient DETR: Improving End-to-End Object Detector with Dense Prior|Zhuyu Yao|2021 arXiv|[2104.01318](https://arxiv.org/abs/2104.01318)|
|S13|空间注意力 · SMCA|Fast Convergence of DETR with Spatially Modulated Co-Attention|Peng Gao|ICCV 2021|[2101.07448](https://arxiv.org/abs/2101.07448) · [出处](https://openaccess.thecvf.com/content/ICCV2021/papers/Gao_Fast_Convergence_of_DETR_With_Spatially_Modulated_Co-Attention_ICCV_2021_paper.pdf)|
|S14|样本不平衡 · RetinaNet|Focal Loss for Dense Object Detection|Tsung-Yi Lin|ICCV 2017|[1708.02002](https://arxiv.org/abs/1708.02002)|
|S15|框回归 · GIoU|Generalized Intersection over Union: A Metric and A Loss for Bounding Box Regression|Hamid Rezatofighi|CVPR 2019|[1902.09630](https://arxiv.org/abs/1902.09630)|
|S16|分布损失 · GFL|Generalized Focal Loss: Learning Qualified and Distributed Bounding Boxes for Dense Object Detection|Xiang Li|NeurIPS 2020|[2006.04388](https://arxiv.org/abs/2006.04388) · [出处](https://proceedings.neurips.cc/paper/2020/hash/f0bda020d2470f2e74990a07a607ebd9-Abstract.html)|
|S17|最优传输 · OTA|OTA: Optimal Transport Assignment for Object Detection|Zheng Ge|CVPR 2021|[2103.14259](https://arxiv.org/abs/2103.14259)|
|S18|任务对齐 · TOOD|TOOD: Task-aligned One-stage Object Detection|Chengjian Feng|ICCV 2021|[2108.07755](https://arxiv.org/abs/2108.07755)|
|S19|实时检测 · RT-DETRv2|RT-DETRv2: Improved Baseline with Bag-of-Freebies for Real-Time Detection Transformer|Wenyu Lv|2024 arXiv|[2407.17140](https://arxiv.org/abs/2407.17140) · [出处](https://dblp.org/rec/journals/corr/abs-2407-17140.html)|
|S20|实时检测 · YOLOv10|YOLOv10: Real-Time End-to-End Object Detection|Ao Wang|† NeurIPS 2024|[2405.14458](https://arxiv.org/abs/2405.14458)|
|S21|两阶段检测 · Faster-RCNN|Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks|Shaoqing Ren|NeurIPS 2015|[1506.01497](https://arxiv.org/abs/1506.01497) · [出处](https://proceedings.neurips.cc/paper/2015/hash/14bfa6bb14875e45bba028a21ed38046-Abstract.html)|
|S22|无锚检测 · FCOS|FCOS: Fully Convolutional One-Stage Object Detection|Zhi Tian|ICCV 2019|[1904.01355](https://arxiv.org/abs/1904.01355)|
|S23|稀疏预测 · Sparse-RCNN|Sparse R-CNN: End-to-End Object Detection with Learnable Proposals|Peize Sun|CVPR 2021|[2011.12450](https://arxiv.org/abs/2011.12450) · [出处](https://openaccess.thecvf.com/content/CVPR2021/papers/Sun_Sparse_R-CNN_End-to-End_Object_Detection_With_Learnable_Proposals_CVPR_2021_paper.pdf)|
|S24|集合理论 · Deep-Sets|Deep Sets|Manzil Zaheer|† NeurIPS 2017|[1703.06114](https://arxiv.org/abs/1703.06114)|
|S25|集合理论 · Set-Transformer|Set Transformer: A Framework for Attention-based Permutation-Invariant Neural Networks|Juho Lee|† ICML 2019|[1810.00825](https://arxiv.org/abs/1810.00825)|
|S26|视觉骨干 · ViT|An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale|Alexey Dosovitskiy|ICLR 2021|[2010.11929](https://arxiv.org/abs/2010.11929)|
|S27|视觉骨干 · Swin|Swin Transformer: Hierarchical Vision Transformer using Shifted Windows|Ze Liu|ICCV 2021|[2103.14030](https://arxiv.org/abs/2103.14030) · [出处](https://openaccess.thecvf.com/content/ICCV2021/papers/Liu_Swin_Transformer_Hierarchical_Vision_Transformer_Using_Shifted_Windows_ICCV_2021_paper.pdf)|
|S28|动态计算 · DynamicViT|DynamicViT: Efficient Vision Transformers with Dynamic Token Sparsification|Yongming Rao|† NeurIPS 2021|[2106.02034](https://arxiv.org/abs/2106.02034)|
|S29|置信度 · 校准|On Calibration of Modern Neural Networks|Chuan Guo|† ICML 2017|[1706.04599](https://arxiv.org/abs/1706.04599)|
|S30|多任务优化 · PCGrad|Gradient Surgery for Multi-Task Learning|Tianhe Yu|† NeurIPS 2020|[2001.06782](https://arxiv.org/abs/2001.06782)|

<a id="original"></a>

## 原库 56 篇查重索引

|编号|年份|题名|作者简记|原记录出处|入口|
|---|---|---|---|---|---|
|R01|2009|Stimulus type, level of categorization, and spatial-frequencies utilization: implications for perceptual categorization hierarchies|Harel & Bentin|JEP: HPP|[10.1037/a0013621](https://pubmed.ncbi.nlm.nih.gov/19653764/)|
|R02|2017|Object Categorization in Finer Levels Relies More on Higher Spatial Frequencies and Takes Longer|Ashtiani 等|Frontiers in Psychology|[10.3389/fpsyg.2017.01261](https://pubmed.ncbi.nlm.nih.gov/28790954/)|
|R03|2009|How many pixels make an image?|Torralba|Visual Neuroscience|[10.1017/S0952523808080930](https://pubmed.ncbi.nlm.nih.gov/19216820/)|
|R04|2016|Atoms of recognition in human and computer vision|Ullman 等|PNAS|[10.1073/pnas.1513198113](https://pubmed.ncbi.nlm.nih.gov/26884200/)|
|R05|2005|Optimal eye movement strategies in visual search|Najemnik & Geisler|Nature|[10.1038/nature03390](https://pubmed.ncbi.nlm.nih.gov/15772663/)|
|R06|2021|Dynamic Resolution Network|M. Zhu 等|NeurIPS|[arXiv:2106.02898](https://arxiv.org/abs/2106.02898)|
|R07|2020|Resolution Adaptive Networks for Efficient Inference|L. Yang 等|CVPR|[arXiv:2003.07326](https://arxiv.org/abs/2003.07326)|
|R08|2019|AdaScale: Towards Real-time Video Object Detection Using Adaptive Scaling|Chin 等|arXiv|[arXiv:1902.02910](https://arxiv.org/abs/1902.02910)|
|R09|2023|小目标检测研究综述|潘晓英等|中国图象图形学报|[10.11834/jig.220455](https://cjig.cn/zh/article/doi/10.11834/jig.220455/)|
|R10|2023|Towards Large-Scale Small Object Detection: Survey and Benchmarks|Cheng 等|IEEE TPAMI|[10.1109/TPAMI.2023.3290594](https://arxiv.org/abs/2207.14096)|
|R11|2016|Deep Residual Learning for Image Recognition|He 等|CVPR|[arXiv:1512.03385](https://arxiv.org/abs/1512.03385)|
|R12|2017|Attention Is All You Need|Vaswani 等|NeurIPS|[arXiv:1706.03762](https://arxiv.org/abs/1706.03762)|
|R13|2017|Feature Pyramid Networks for Object Detection|Lin 等|CVPR|[原入口](https://openaccess.thecvf.com/content_cvpr_2017/papers/Lin_Feature_Pyramid_Networks_CVPR_2017_paper.pdf)|
|R14|2018|An Analysis of Scale Invariance in Object Detection – SNIP|Singh & Davis|CVPR|[原入口](https://openaccess.thecvf.com/content_cvpr_2018/CameraReady/0552.pdf)|
|R15|2019|Learning Spatial Fusion for Single-Shot Object Detection|S. Liu 等|arXiv|[arXiv:1911.09516](https://arxiv.org/abs/1911.09516)|
|R16|2019|Fixing the train-test resolution discrepancy|Touvron 等|NeurIPS|[arXiv:1906.06423](https://arxiv.org/abs/1906.06423)|
|R17|2020|End-to-End Object Detection with Transformers|Carion 等|ECCV|[arXiv:2005.12872](https://arxiv.org/abs/2005.12872)|
|R18|2021|Deformable DETR: Deformable Transformers for End-to-End Object Detection|X. Zhu 等|ICLR|[arXiv:2010.04159](https://arxiv.org/abs/2010.04159)|
|R19|2023|Lite DETR: An Interleaved Multi-Scale Encoder for Efficient DETR|F. Li 等|CVPR|[arXiv:2303.07335](https://arxiv.org/abs/2303.07335)|
|R20|2024|DETRs Beat YOLOs on Real-time Object Detection|Zhao 等|CVPR|[arXiv:2304.08069](https://arxiv.org/abs/2304.08069)|
|R21|2024|Small Object Detection by DETR via Information Augmentation and Adaptive Feature Fusion|J. Huang & H. Wang|arXiv|[arXiv:2401.08017](https://arxiv.org/abs/2401.08017)|
|R22 待补全文|2025|TS-DETR: Multi-scale DETR for traffic sign detection and recognition|Cui、Han、Guo|Pattern Recognition Letters|[10.1016/j.patrec.2025.01.027](https://doi.org/10.1016/j.patrec.2025.01.027)|
|R23|2022|Sparse DETR: Efficient End-to-End Object Detection with Learnable Sparsity|Roh 等|ICLR|[arXiv:2111.14330](https://arxiv.org/abs/2111.14330)|
|R24|2024|DQ-DETR: DETR with Dynamic Query for Tiny Object Detection|Y.-X. Huang 等|ECCV|[arXiv:2404.03507](https://arxiv.org/abs/2404.03507)|
|R25|2018|Dynamic Zoom-in Network for Fast Object Detection in Large Images|Gao 等|CVPR|[arXiv:1711.05187](https://arxiv.org/abs/1711.05187)|
|R26|2019|AutoFocus: Efficient Multi-Scale Inference|Najibi 等|ICCV|[原入口](https://openaccess.thecvf.com/content_ICCV_2019/papers/Najibi_AutoFocus_Efficient_Multi-Scale_Inference_ICCV_2019_paper.pdf)|
|R27|2020|Efficient Object Detection in Large Images using Deep Reinforcement Learning|Uzkent、Yeh、Ermon|WACV|[arXiv:1912.03966](https://arxiv.org/abs/1912.03966)|
|R28 待补全文|2021|Selective region enlargement network for fast object detection in high resolution images|Leng、Liu、Gao|Neurocomputing|[10.1016/j.neucom.2021.08.015](https://doi.org/10.1016/j.neucom.2021.08.015)|
|R29|2023|AdaZoom: Towards Scale-Aware Large Scene Object Detection|Xu、Li、Wang|IEEE TMM|[10.1109/TMM.2022.3178871](https://doi.org/10.1109/TMM.2022.3178871)|
|R30|2021|FOVEA: Foveated Image Magnification for Autonomous Navigation|Thavamani 等|ICCV|[arXiv:2108.12102](https://arxiv.org/abs/2108.12102)|
|R31|2022|QueryDet: Cascaded Sparse Query for Accelerating High-Resolution Small Object Detection|C. Yang 等|CVPR|[arXiv:2103.09136](https://arxiv.org/abs/2103.09136)|
|R32|2022|Slicing Aided Hyper Inference and Fine-tuning for Small Object Detection|Akyon 等|arXiv|[arXiv:2202.06934](https://arxiv.org/abs/2202.06934)|
|R33|2023|Cascaded Zoom-in Detector for High Resolution Aerial Images|Meethal 等|arXiv|[arXiv:2303.08747](https://arxiv.org/abs/2303.08747)|
|R34|2026|MRU-YOLO: Marginal-Utility-Guided Selective Local Re-Observation for Small-Object Detection in UAV Imagery|J. Chen 等|Remote Sensing|[10.3390/rs18162680](https://www.mdpi.com/2072-4292/18/16/2680)|
|R35|2026|When Does Sliced Inference Pay Off? Resolution, Tiling and Dense Fusion for Small Object Detection|Becker 等|arXiv|[arXiv:2611.12657](https://arxiv.org/abs/2611.12657)|
|R36|2026|GRAIN: Shared-Budget Complementary Re-observation for Object Detection|C. Zhou 等|arXiv|[arXiv:2611.30770](https://arxiv.org/abs/2611.30770)|
|R37|2026|A Coarse-to-Fine Cascade for Fine-Grained Small-Object Traffic Sign Detection: Revisiting the Category-Granularity Bottleneck|J. Liu 等|Sensors|[10.3390/s26227097](https://www.mdpi.com/1424-8220/26/22/7097)|
|R38|2016|Traffic-Sign Detection and Classification in the Wild|Z. Zhu 等|CVPR|[原入口](https://cg.cs.tsinghua.edu.cn/traffic-sign/0682.pdf)|
|R39|2020|Detection and Tracking Meet Drones Challenge|P. Zhu 等|arXiv|[arXiv:2001.06303](https://arxiv.org/abs/2001.06303)|
|R40|2023|Small Object Detection via Coarse-to-fine Proposal Generation and Imitation Learning|Yuan 等|ICCV|[原入口](https://openaccess.thecvf.com/content/ICCV2023/papers/Yuan_Small_Object_Detection_via_Coarse-to-fine_Proposal_Generation_and_Imitation_Learning_ICCV_2023_paper.pdf)|
|R41|2023|When Does Confidence-Based Cascade Deferral Suffice?|Jitkrittum 等|NeurIPS|[10.52202/075280-0431](https://proceedings.neurips.cc/paper_files/paper/2023/hash/1f09e1ee5035a4c3fe38a5681cae5815-Abstract-Conference.html)|
|R42|2023|Learning to Maximize Mutual Information for Dynamic Feature Selection|Covert 等|ICML|[原入口](https://proceedings.mlr.press/v202/covert23a/covert23a.pdf)|
|R43|2020|TIDE: A General Toolbox for Identifying Object Detection Errors|Bolya 等|ECCV|[arXiv:2008.08115](https://arxiv.org/abs/2008.08115)|
|R44|2023|The Box Size Confidence Bias Harms Your Object Detector|Gilg 等|WACV|[原入口](https://openaccess.thecvf.com/content/WACV2023/papers/Gilg_The_Box_Size_Confidence_Bias_Harms_Your_Object_Detector_WACV_2023_paper.pdf)|
|R45|2020|PointRend: Image Segmentation As Rendering|Kirillov 等|CVPR|[原入口](https://openaccess.thecvf.com/content_CVPR_2020/papers/Kirillov_PointRend_Image_Segmentation_As_Rendering_CVPR_2020_paper.pdf)|
|R46|2022|Differentiable Zooming for Multiple Instance Learning on Whole-Slide Images|Thandiackal 等|arXiv|[arXiv:2204.12454](https://arxiv.org/abs/2204.12454)|
|R47|2022|Dynamic Low-Resolution Distillation for Cost-Efficient End-to-End Text Spotting|Y. Chen 等|arXiv|[arXiv:2207.06694](https://arxiv.org/abs/2207.06694)|
|R48|2024|V*: Guided Visual Search as a Core Mechanism in Multimodal LLMs|Wu & Xie|CVPR|[arXiv:2312.14135](https://arxiv.org/abs/2312.14135)|
|R49|2020|Glance and Focus: a Dynamic Approach to Reducing Spatial Redundancy in Image Classification|Y. Wang 等|NeurIPS|[arXiv:2010.05300](https://arxiv.org/abs/2010.05300)|
|R50|2021|Dynamic Neural Networks: A Survey|Y. Han 等|arXiv|[arXiv:2102.04906](https://arxiv.org/abs/2102.04906)|
|R51 待补全文|2025|Adaptive DETR: A framework with dynamic sampling points and feature-guided adaptive attention updates|B. Li 等|CVIU|[10.1016/j.cviu.2025.104481](https://doi.org/10.1016/j.cviu.2025.104481)|
|R52 待补全文|2026|DG-DETR: Density-guided dynamic query detection transformer for efficient tiny object detection|S. Wang & W. Yang|Image and Vision Computing|[10.1016/j.imavis.2026.106190](https://doi.org/10.1016/j.imavis.2026.106190)|
|R53|2026|Dynamic Query as Budgeting for Tiny Object Detection|Y. Zhang 等|arXiv|[arXiv:2610.33430](https://arxiv.org/abs/2610.33430)|
|R54|2026|Look Again, Then Trust: Question-Conditioned Zooming for Low-Resolution VLM Inference|Do、Nguyen、Truong|arXiv|[arXiv:2612.05322](https://arxiv.org/abs/2612.05322)|
|R55|2021|Multi-Scale Aligned Distillation for Low-Resolution Detection|Qi 等|CVPR|[原入口](https://openaccess.thecvf.com/content/CVPR2021/papers/Qi_Multi-Scale_Aligned_Distillation_for_Low-Resolution_Detection_CVPR_2021_paper.pdf)|
|R56|2026|Adaptive Image Zoom-in with Bounding Box Transformation for UAV Object Detection|T. Wang 等|ISPRS JPRS|[10.1016/j.isprsjprs.2026.01.036](https://arxiv.org/abs/2602.07512)|

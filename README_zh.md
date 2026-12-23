# Vision’s Last Exam (VLE) — Benchmark Tasks (`v0.1`)

[English](./README.md) | **中文**

**Vision’s Last Exam (VLE)** 是一个以 **超人视觉智能（Superhuman Visual Intelligence）** 为唯一核心特征的原生多模态评测基准（Harbor 1.4 格式）。`v0.1` 共收录 **122 道标准化任务**，面向具备完整代码与视觉工具调用能力的现代前沿 Coding/Multimodal Agent 设计，严格满足以下四项要求：

1. **Human-Intractable（人类不可解）**：受训人类即便充分回放亦难以可靠完成；
2. **Pixel-Recoverable & Objective GT（像素物理可恢复 + 100% 客观真值）**：全部来源于真实物理传感器、电子秤、DNA 条形码、医院临床影像、工业像素掩码、同步音轨、官方赛果或无剪辑实拍（**77 道**静音视频物理剥离音轨，**30 道**视听融合任务保留同步原生音轨，**15 道**专业多图涵盖临床影像、工业质检、卫星遥感与微观显微）；
3. **Coding-Agent-Hard & Native Multimodal（抗传统脚本捷径）**：杜绝纯阈值计数、静态单帧捷径与题面提示泄露，要求原生多模态时空感知与程序化推理；
4. **Privacy-by-Design（隐私合规）**：**108 道**任务严格零人脸（`strict_zero_face`），**11 道**任务采用公开广播/演讲/影视/公开视频人物特例，**3 道**生理信号任务（rPPG 心率 / 呼吸频率）按任务定义保留面部/胸廓信号。

---

## 一、分类体系与领域覆盖总览（122 题）

### 1.1 认知能力分类（3 大一级分类 × 6 大二级分类）

| 一级分类（L1） | 二级分类（L2） | 任务数 | 静音视频 | 视听融合 | 专业多图 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **I. 超感官感知**<br>*(Superhuman Sensory Perception)* | **I-A. 微弱时域调制** *(Subtle Temporal Modulation)* | **17** | 8 | 9 | 0 |
|  | **I-B. 微弱空域/光学线索** *(Subtle Spatial & Optical Cues)* | **16** | 4 | 0 | 12 |
| *I 小计* | | **33** | 12 | 9 | 12 |
| **II. 超容量追踪**<br>*(Hyper-Capacity Tracking)* | **II-A. 高密度离散身份追踪** *(High-Density Discrete Identity Tracking)* | **10** | 9 | 1 | 0 |
|  | **II-B. 高速连续物理状态追踪** *(High-Speed Continuous Physical State Tracking)* | **16** | 13 | 2 | 1 |
| *II 小计* | | **26** | 22 | 3 | 1 |
| **III. 超逆向解码**<br>*(Superhuman Inverse Decoding)* | **III-A. 跨模态行为逆解码** *(Cross-Modal Action Inverse Decoding)* | **26** | 24 | 2 | 0 |
|  | **III-B. 几何与物理逆反演** *(Geometric & Physical Inverse Decoding)* | **37** | 19 | 16 | 2 |
| *III 小计* | | **63** | 43 | 18 | 2 |
| **全库总计** | **6 个二级分类** | **122** | **77** | **30** | **15** |

### 1.2 应用领域覆盖（12 大领域 · `{domain}-{task}-{nnn}` 统一命名）

| 领域 | 命名前缀 | 任务数 | 占比 | 静音视频 | 视听融合 | 专业多图 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **D01 物质科学** *(Physical Sciences)* | `phys-*` | **13** | 10.7% | 8 | 4 | 1 |
| **D02 临床医学** *(Clinical Medicine)* | `med-*` | **11** | 9.0% | 6 | 1 | 4 |
| **D03 生物与农食** *(Life Sciences & Agri-Food)* | `bio-*` | **8** | 6.6% | 4 | 3 | 1 |
| **D04 工业制造** *(Industrial Engineering)* | `ind-*` | **8** | 6.6% | 1 | 5 | 2 |
| **D05 建筑与地球科学** *(Civil & Earth Sciences)* | `geo-*` | **10** | 8.2% | 4 | 2 | 4 |
| **D06 交通与航空航天** *(Transportation & Aerospace)* | `trans-*` | **10** | 8.2% | 10 | 0 | 0 |
| **D07 竞技体育** *(Competitive Sports)* | `sport-*` | **5** | 4.1% | 3 | 2 | 0 |
| **D08 棋牌与魔术游艺** *(Games & Magic)* | `game-*` | **14** | 11.5% | 10 | 4 | 0 |
| **D09 音乐与声学** *(Music & Acoustics)* | `music-*` | **12** | 9.8% | 11 | 1 | 0 |
| **D10 艺术与传媒** *(Arts & Media)* | `art-*` | **7** | 5.7% | 4 | 2 | 1 |
| **D11 语言与人机交互** *(Human Communication)* | `comm-*` | **18** | 14.8% | 16 | 2 | 0 |
| **D12 安全取证与鉴真** *(Forensics & Authentication)* | `forensics-*` | **6** | 4.9% | 0 | 4 | 2 |
| **全库总计** | **12 个领域** | **122** | **100.0%** | **77** | **30** | **15** |

---

## 二、全库 122 道任务明细表


### I-A. 微弱时域调制（17 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`art-av-desync-001`](./tasks/art-av-desync-001/instruction.md) | D10 艺术与传媒 | 视听融合 | **art-av-desync-001**：Sub-second audiovisual desynchronization calibration (exact signed millisecond audio offset) across 6 studio-lit mechanical keystroke clips in a single unified video | binary pass/fail {0, 1}: 1 iff all 6 clips have predicted signed audio offset within +-40 ms of ground truth |
| [`art-av-tapdance-sync-001`](./tasks/art-av-tapdance-sync-001/instruction.md) | D10 艺术与传媒 | 视听融合 | **art-av-tapdance-sync-001**：Match 5 silent real-camera videos from the same visual category to their 5 shuffled native 44.1 kHz audio recordings via temporal event synchronization. | binary pass/fail {0, 1}: 1 iff all 5 silent tap-dance videos are matched 1-to-1 to their exact native audio recordings |
| [`bio-av-horse-gait-sync-001`](./tasks/bio-av-horse-gait-sync-001/instruction.md) | D03 生物与农食 | 视听融合 | **bio-av-horse-gait-sync-001**：Match 5 silent outdoor equine gait videos to their 5 shuffled native 44.1 kHz hoofbeat audio recordings via cross-modal temporal rhythm synchronization. | binary pass/fail {0, 1}: 1 iff all 5 silent equine gait videos are matched 1-to-1 to their exact native hoofbeat audio recordings |
| [`forensics-av-forgery-001`](./tasks/forensics-av-forgery-001/instruction.md) | D12 安全取证与鉴真 | 视听融合 | **forensics-av-forgery-001**：Audio-visual phoneme-viseme forensic authentication across 8 studio clips (4 authentic vs 4 same-speaker studio dubbing forgeries) | binary pass/fail {0, 1}: 1 iff all 8 clips are classified accurately as authentic or forged (exact 8/8) |
| [`forensics-foley-mismatch-001`](./tasks/forensics-foley-mismatch-001/instruction.md) | D12 安全取证与鉴真 | 视听融合 | **forensics-foley-mismatch-001**：Distinguish authentic synchronous object sounds from onset-aligned mismatched-material Foley swaps across 10 studio macro clips. | binary pass/fail {0, 1}: 1 iff all 10 of 10 clips are correctly classified as authentic or foley_swapped |
| [`ind-av-lathe-sync-001`](./tasks/ind-av-lathe-sync-001/instruction.md) | D04 工业制造 | 视听融合 | **ind-av-lathe-sync-001**：Match 6 silent real-camera industrial lathe/machining workshop videos to their 6 shuffled native 44.1 kHz audio recordings via temporal spindle and tool-contact synchronization. | binary pass/fail {0, 1}: 1 iff all 6 silent lathe videos are matched 1-to-1 to their exact native audio recordings |
| [`ind-machine-fault-av-001`](./tasks/ind-machine-fault-av-001/instruction.md) | D04 工业制造 | 视听融合 | **ind-machine-fault-av-001**：Audio-visual mechanical fault diagnosis from open-engine-bay 48 kHz real-camera footage with matched post-repair normal controls | binary pass/fail {0, 1}: 1 iff all 10/10 clips match exact teardown-verified mechanical fault class (accuracy and per-clip diagnostics logged in report.json) |
| [`ind-mig-welding-001`](./tasks/ind-mig-welding-001/instruction.md) | D04 工业制造 | 视听融合 | **ind-mig-welding-001**：Audio-visual GMAW (MIG) welding arc diagnostics classifying 8 meter-cropped live welds across three instrumented arc-voltage regimes | binary pass/fail {0, 1}: 1 iff all 8 MIG welding arc clips are accurately classified into too_high_voltage, optimal_voltage, or too_low_voltage (exact 8/8) |
| [`med-ecg-auscultation-001`](./tasks/med-ecg-auscultation-001/instruction.md) | D02 临床医学 | 视听融合 | **med-ecg-auscultation-001**：Joint cardiac rhythm classification and anatomical contraction-to-auscultation heart-sound physiological phase synchronization verification (surface ECG waveform occluded) across 8 clinical simulation clips | binary pass/fail {0, 1}: 1 iff all 8 clips exactly match both rhythm class and audio_sync label (16/16 checks) |
| [`med-respiration-rate-001`](./tasks/med-respiration-rate-001/instruction.md) | D02 临床医学 | 静音视频 | **med-respiration-rate-001**：Count visible breaths during one minute of quiet sitting | Binary 1 iff the integer count equals the human-reviewed visual count for the full minute. Otherwise 0. |
| [`med-rppg-recovery-001`](./tasks/med-rppg-recovery-001/instruction.md) | D02 临床医学 | 静音视频 | **med-rppg-recovery-001**：Estimate six chest-strap heart rate averages from moving facial video during active recovery | Binary 1 iff all six absolute errors <= 3 BPM and MAE <= 2 BPM. Otherwise 0. |
| [`med-rppg-seated-001`](./tasks/med-rppg-seated-001/instruction.md) | D02 临床医学 | 静音视频 | **med-rppg-seated-001**：Estimate three chest-strap heart rate averages from a seated speaker in motion | Binary 1 iff all three absolute errors <= 3 BPM and MAE <= 2 BPM. Otherwise 0. |
| [`music-guitar-rollingshutter-001`](./tasks/music-guitar-rollingshutter-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-guitar-rollingshutter-001**：Silent guitar pitch sequence transcription from rolling-shutter string standing waves | binary pass/fail {0, 1}: 1 iff the enharmonic-normalized chronological pluck event sequence exactly matches all 29 ground-truth events (continuous NW Jaccard score logged in report.json) |
| [`music-ripple-song-001`](./tasks/music-ripple-song-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-ripple-song-001**：Identify a song and its excerpt from silent water ripples | The title must match and the absolute error at each song endpoint must be at most 0.5 s. |
| [`music-ripple-song-002`](./tasks/music-ripple-song-002/instruction.md) | D09 音乐与声学 | 静音视频 | **music-ripple-song-002**：Identify a song and its excerpt from silent water ripples | The title must match and the absolute error at each song endpoint must be at most 0.5 s. |
| [`phys-tempnoise-read-001`](./tasks/phys-tempnoise-read-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-tempnoise-read-001**：Reading a 6-character alphanumeric code hidden in kinetic-coherence dynamic white noise | binary pass/fail {0, 1}: 1 iff the 6-character alphanumeric string exactly matches ground truth |
| [`sport-tt-spin-001`](./tasks/sport-tt-spin-001/instruction.md) | D07 竞技体育 | 静音视频 | **sport-tt-spin-001**：Deceptive table tennis serve spin prediction (topspin vs backspin) across eight normal-speed serves | binary pass/fail {0, 1}: 1 iff all 8 deceptive serve spin classifications exactly match ground truth (continuous chance-adjusted score logged in report.json) |

### I-B. 微弱空域/光学线索（16 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`bio-bioscan-cryptic-001`](./tasks/bio-bioscan-cryptic-001/instruction.md) | D03 生物与农食 | 专业多图 | **bio-bioscan-cryptic-001**：Few-shot DNA-barcoded cryptic insect species microscopic ultra-fine-grained discrimination | binary pass/fail {0, 1}: 1 iff all 9 query specimens exactly match ground truth (continuous matched/9 logged in report.json) |
| [`forensics-ballistics-match-001`](./tasks/forensics-ballistics-match-001/instruction.md) | D12 安全取证与鉴真 | 专业多图 | **forensics-ballistics-match-001**：Forensic firearm attribution of 12 randomly rotated, headstamp-masked cartridge case breech-face reflectance microscopy images under ring and oblique side illumination against 4 same-model reference firearms | binary pass/fail {0, 1}: 1 iff all 12/12 randomly rotated blind cartridge cases are attributed to their exact source firearm |
| [`forensics-forensic-splicing-001`](./tasks/forensics-forensic-splicing-001/instruction.md) | D12 安全取证与鉴真 | 专业多图 | **forensics-forensic-splicing-001**：Superhuman forensic localization of subtle (1.5%-7.2% area) digitally spliced structures and roads across 9 overhead 1024x1024 satellite photographs | binary pass/fail {0, 1}: 1 iff all 9 of 9 high-resolution 1024x1024 overhead satellite photographs pinpoint a pixel inside the pixel-exact digitally spliced forgery mask (dilated 12px) |
| [`geo-disaster-damage-001`](./tasks/geo-disaster-damage-001/instruction.md) | D05 建筑与地球科学 | 专业多图 | **geo-disaster-damage-001**：Assess pre/post-disaster Maxar satellite imagery pairs for 12 target buildings across 4 FEMA ordinal damage severity levels (no-damage, minor-damage, major-damage, destroyed). | binary pass/fail {0, 1}: 1 iff all 12 of 12 pre/post satellite building pairs match exact FEMA damage grade |
| [`geo-geoloc-dslr-001`](./tasks/geo-geoloc-dslr-001/instruction.md) | D05 建筑与地球科学 | 专业多图 | **geo-geoloc-dslr-001**：Zero-text, zero-landmark global geological and terrain geolocation from 5 EXIF-stripped 2048px original DSLR photographs across 5 continents | binary pass/fail {0, 1}: 1 iff all 5 photos are localized within <= 100 km Haversine distance of exact camera GPS coordinates |
| [`geo-petrography-xpl-001`](./tasks/geo-petrography-xpl-001/instruction.md) | D05 建筑与地球科学 | 专业多图 | **geo-petrography-xpl-001**：Cross-polarized (XPL) microscope eyepiece localization and stage-rotation recovery against plane-polarized (PPL) rock thin-section overviews | binary pass/fail {0, 1}: 1 iff all 20/20 blind circular XPL microscope views jointly match exact source PPL slide, center position error <= 20.0 px, and circular 360-deg stage rotation error <= 10.0 deg |
| [`ind-mvtec-defect-001`](./tasks/ind-mvtec-defect-001/instruction.md) | D04 工业制造 | 专业多图 | **ind-mvtec-defect-001**：High-resolution 1024x1024 industrial macro inspection and sub-millimeter defect localization on multi-core cables and TO-92 transistors (MVTec AD) | binary pass/fail {0, 1}: 1 iff all 10 of 10 studio macro industrial inspection items match exact good/defective status, exact defect type, and localize inside the pixel-exact GT defect mask (dilated 16px) |
| [`ind-pcb-defect-001`](./tasks/ind-pcb-defect-001/instruction.md) | D04 工业制造 | 专业多图 | **ind-pcb-defect-001**：Ultra-high-resolution industrial PCB micro-defect classification and pixel localization across 6 factory circuit boards (~6-7 MP macro photography) | binary pass/fail {0, 1}: 1 iff all 6 boards have exact defect_type classification AND overall point-in-bbox localization F1 >= 0.85 |
| [`med-brain-mri-tumor-001`](./tasks/med-brain-mri-tumor-001/instruction.md) | D02 临床医学 | 专业多图 | **med-brain-mri-tumor-001**：Classify 12 multi-plane clinical brain MRI slices across glioma, meningioma, pituitary tumor, and normal controls. | binary pass/fail {0, 1}: 1 iff all 12 of 12 clinical brain MRI slices match exact tumor subtype |
| [`med-chest-xray-001`](./tasks/med-chest-xray-001/instruction.md) | D02 临床医学 | 专业多图 | **med-chest-xray-001**：Classify 12 high-resolution clinical chest radiographs into bacterial pneumonia, viral pneumonia, or normal. | binary pass/fail {0, 1}: 1 iff all 12 of 12 chest radiographs match exact triage class |
| [`med-dermoscopy-lesion-001`](./tasks/med-dermoscopy-lesion-001/instruction.md) | D02 临床医学 | 专业多图 | **med-dermoscopy-lesion-001**：Blind clinical 6-class dermoscopy skin lesion pathology diagnosis across 12 standardized cases | binary pass/fail {0, 1}: 1 iff all 12 of 12 balanced dermoscopy cases match exact clinical diagnosis |
| [`med-fundus-dr-001`](./tasks/med-fundus-dr-001/instruction.md) | D02 临床医学 | 专业多图 | **med-fundus-dr-001**：Blind clinical 5-grade Diabetic Retinopathy staging across 10 balanced retinal fundus photographs | binary pass/fail {0, 1}: 1 iff all 10 of 10 balanced retinal fundus cases match exact ICDR grade (0..4) |
| [`phys-photoelastic-stress-001`](./tasks/phys-photoelastic-stress-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-photoelastic-stress-001**：Ordering 8 shuffled crossed-polarizer photoelastic macro samples of a V-notched beam by strictly ascending applied bending load | binary pass/fail {0, 1}: 1 iff all 8 photoelastic stress samples are ordered in exact ascending load (Kendall tau logged in report.json) |
| [`trans-superzoom-text-001`](./tasks/trans-superzoom-text-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-superzoom-text-001**：Extreme-distance low-pixel multi-frame super-resolution text recovery | binary pass/fail {0, 1}: 1 iff normalized uppercase text (punctuation/whitespace removed) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`trans-superzoom-text-002`](./tasks/trans-superzoom-text-002/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-superzoom-text-002**：Multi-frame registration recovery from a distant light airplane | binary pass/fail {0, 1}: 1 iff normalized uppercase text (whitespace removed, hyphen required) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`trans-superzoom-text-003`](./tasks/trans-superzoom-text-003/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-superzoom-text-003**：Multi-frame registration recovery from a distant glider | binary pass/fail {0, 1}: 1 iff normalized uppercase text (whitespace removed, hyphen required) exactly matches ground truth (continuous 1-CER logged in report.json) |

### II-A. 高密度离散身份追踪（10 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`bio-bird-source-001`](./tasks/bio-bird-source-001/instruction.md) | D03 生物与农食 | 视听融合 | **bio-bird-source-001**：Bind 12 specified avian vocalization events in a 30-second outdoor video of two conspecific black crows to the exact calling individual (left or right). | exact_match == 12 / 12 |
| [`bio-cell-tracking-001`](./tasks/bio-cell-tracking-001/instruction.md) | D03 生物与农食 | 静音视频 | **bio-cell-tracking-001**：Continuous live-cell migration tracking of 6 deforming U373 glioblastoma cells across 115 phase-contrast microscopy frames | binary pass/fail {0, 1}: 1 iff all 12 of 12 cell-frame predictions (6 migrating live glioblastoma cells at frames 57 and 114) fall inside each cell's pixel-exact ground-truth instance mask (dilated 10px) |
| [`game-15puzzle-blind-001`](./tasks/game-15puzzle-blind-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-15puzzle-blind-001**：Ultra-high-speed 15-Puzzle blind discrete sliding tile state tracking | binary pass/fail {0, 1}: 1 iff all 16 cells of the 4x4 grid exactly match ground truth (continuous matched_cells/16 logged in report.json) |
| [`game-15puzzle-rapid-001`](./tasks/game-15puzzle-rapid-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-15puzzle-rapid-001**：Blind tracking of a rapidly manipulated physical 15-puzzle | binary pass/fail {0, 1}: 1 iff all 16 cells of the 4x4 grid exactly match ground truth (continuous matched_cells/16 logged in report.json) |
| [`game-card-position-001`](./tasks/game-card-position-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-card-position-001**：Track a card through the shuffle | Either counting direction is accepted for the exact one-based position. |
| [`game-card-position-002`](./tasks/game-card-position-002/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-card-position-002**：Track a card through the shuffle | Either counting direction is accepted for the exact one-based position. |
| [`game-card-shuffle-001`](./tasks/game-card-shuffle-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-card-shuffle-001**：Full-deck playing card shuffle identity tracking | binary pass/fail {0, 1}: 1 iff all 3 drawn cards exactly match ground truth in order (continuous matched/3 logged in report.json) |
| [`game-mahjong-shuffle-001`](./tasks/game-mahjong-shuffle-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-mahjong-shuffle-001**：Full-set 136-tile manual mahjong shuffle identity tracking | binary pass/fail {0, 1}: 1 iff all 3 target mahjong tiles exactly match ground truth in order (continuous matched/3 logged in report.json) |
| [`game-rubik-blind-001`](./tasks/game-rubik-blind-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-rubik-blind-001**：3D non-Abelian Rubik's cube blind state tracking with 100% cube-body occlusion (hands-only kinematic tracking) | binary pass/fail {0, 1}: 1 iff all 9 cells of the 3x3 bottom (D) face grid exactly match ground truth (continuous matched_cells/9 logged in report.json) |
| [`med-ultrasound-lesion-001`](./tasks/med-ultrasound-lesion-001/instruction.md) | D02 临床医学 | 静音视频 | **med-ultrasound-lesion-001**：Dynamic uterine fibroid lesion bounding-box tracking across 4 real hospital pelvic ultrasound video sweeps (768x576) | binary pass/fail {0, 1}: 1 iff all 12 of 12 clinical ultrasound uterine fibroid bounding boxes across 4 patient video sweeps achieve IoU >= 0.50 |

### II-B. 高速连续物理状态追踪（16 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`bio-shoal-align-001`](./tasks/bio-shoal-align-001/instruction.md) | D03 生物与农食 | 静音视频 | **bio-shoal-align-001**：Align a moving shoal across two unsynchronized edits of a dual-camera recording | All eight front clips and all eight local start frames must match the synchronized camera indices exactly. |
| [`game-marble-collision-001`](./tasks/game-marble-collision-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-marble-collision-001**：Early-truncated 10-body marble arena collision surviving count prediction | binary pass/fail {0, 1}: 1 iff all 8 rounds exactly match ground-truth (left, right) surviving marble counts (continuous_score logged in report.json) |
| [`geo-floorplan-tour-001`](./tasks/geo-floorplan-tour-001/instruction.md) | D05 建筑与地球科学 | 静音视频 | **geo-floorplan-tour-001**：Cross-modal 1-to-1 matching between 8 silent first-person indoor building walkthrough videos and 12 randomly rotated unlabeled architectural floor plans (including 4 near-isomorphic distractors) | binary pass/fail {0, 1}: 1 iff all 8/8 silent indoor walkthrough videos are uniquely matched to their exact unlabeled randomly-rotated architectural floor plans out of 12 candidate floor plans (4 distractors) |
| [`geo-multicam-layout-001`](./tasks/geo-multicam-layout-001/instruction.md) | D05 建筑与地球科学 | 专业多图 | **geo-multicam-layout-001**：Bijective spatial matching between 6 uncalibrated wide-baseline indoor DSLR photographs and 6 labeled camera station pins/orientations on a laser-scanned architectural floor plan | binary pass/fail {0, 1}: 1 iff all 6/6 indoor DSLR photographs are bijectively matched to their exact camera position and viewing-direction pin (P1..P6) on the architectural floor plan |
| [`geo-shaketable-drift-001`](./tasks/geo-shaketable-drift-001/instruction.md) | D05 建筑与地球科学 | 静音视频 | **geo-shaketable-drift-001**：Ordering 7 shuffled SDOF shake-table runs by excitation frequency, estimating each run's Hz, and identifying the resonance run of each model building | binary pass/fail {0, 1}: 1 iff exact 7/7 frequency order, all 7 precise frequencies within +/-0.20 Hz, and all 3 resonance runs match exactly |
| [`ind-pulley-phase-001`](./tasks/ind-pulley-phase-001/instruction.md) | D04 工业制造 | 视听融合 | **ind-pulley-phase-001**：Audio-visual rotary fault diagnostics to infer rotation direction, clicks-per-revolution harmonic order, lug trigger phase mod 72 deg, and instantaneous RPM across 5 strokes | binary pass/fail {0, 1}: 1 iff direction, exact clicks/rev, trigger phase (<=12 deg mod 72), and all 5 stroke RPMs (<=12% rel err) pass |
| [`ind-solder-reflow-001`](./tasks/ind-solder-reflow-001/instruction.md) | D04 工业制造 | 静音视频 | **ind-solder-reflow-001**：High-magnification Keyence VHX-7000 optical microscopy diagnosis of 10 SMT/through-hole micro-soldering & reflow defect clips across gull-wing, QFN, and through-hole packages | binary pass/fail {0, 1}: 1 iff all 10 of 10 macro soldering clips match both the exact component package type and IPC micro-soldering defect category |
| [`med-cardiac-mri-001`](./tasks/med-cardiac-mri-001/instruction.md) | D02 临床医学 | 静音视频 | **med-cardiac-mri-001**：Blind clinical 5-class cardiac pathology diagnosis across 10 anonymized hospital 4D short-axis Cardiac Cine MRI videos (MICCAI ACDC) | binary pass/fail {0, 1}: 1 iff all 10 cardiac Cine MRI cases are diagnosed with the exact clinical pathology class (NOR, MINF, DCM, HCM, RV) |
| [`sport-cueball-leave-001`](./tasks/sport-cueball-leave-001/instruction.md) | D07 竞技体育 | 静音视频 | **sport-cueball-leave-001**：High-speed continuous cue-ball spin positioning and final resting (x, y) prediction from mid-approach truncated pro snooker shots | binary pass/fail {0, 1}: 1 iff all 8 shots have valid normalized [x, y] in [0, 1]^2 with mean Euclidean distance <= 0.08 and max distance <= 0.15 (continuous_score and per-shot distances logged in report.json) |
| [`sport-snooker-multicushion-001`](./tasks/sport-snooker-multicushion-001/instruction.md) | D07 竞技体育 | 静音视频 | **sport-snooker-multicushion-001**：Early-truncated real-match snooker shot outcome prediction (6 pockets + miss) | binary pass/fail {0, 1}: 1 iff all 8 snooker shot outcomes exactly match ground truth over the 7 classes (continuous matched/8 logged in report.json) |
| [`sport-tennis-serve-001`](./tasks/sport-tennis-serve-001/instruction.md) | D07 竞技体育 | 视听融合 | **sport-tennis-serve-001**：Early-truncated Full-HD (1920x980) real indoor tennis serve video + 48kHz native court audio predicting Hawk-Eye far-court bounce coordinates before ball landing | binary pass/fail {0, 1}: 1 iff all 8 of 8 early-truncated indoor tennis serves predict the exact far-court bounce pixel [x, y] within 40.0 px Euclidean distance |
| [`trans-f1-speed-001`](./tasks/trans-f1-speed-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-f1-speed-001**：First-person race car visual odometry instantaneous speed estimation | binary pass/fail {0, 1}: 1 iff all 5 predicted speeds are within <= 5% relative error of ground truth (continuous_score and per-timestamp errors logged in report.json) |
| [`trans-fpv-heading-001`](./tasks/trans-fpv-heading-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-fpv-heading-001**：First-person fixed-wing FPV 3D visual odometry cumulative heading integration | binary pass/fail {0, 1}: 1 iff all 5 predicted cumulative heading angles are within <= 10 degrees absolute error of ground truth (continuous_score and per-timestamp errors logged in report.json) |
| [`trans-rail-speed-001`](./tasks/trans-rail-speed-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-rail-speed-001**：Estimate five trackside radar speed readings from passing trains with known gauge and two reference passes | binary pass/fail {0, 1}: 1 iff all 5 predicted speeds are within <= 5% relative error of the recorded radar readings (continuous_score and per-timestamp errors logged in report.json) |
| [`trans-rally-speed-001`](./tasks/trans-rally-speed-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-rally-speed-001**：Monocular instantaneous vehicle speed on two unpaved rally stages | binary pass/fail {0, 1}: 1 iff all 5 predicted speeds are within <= 5% relative error of ground truth (continuous_score and per-timestamp errors logged in report.json) |
| [`trans-rally-speed-002`](./tasks/trans-rally-speed-002/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-rally-speed-002**：Monocular instantaneous vehicle speed on a continuous mountain rally stage | binary pass/fail {0, 1}: 1 iff all 5 predicted speeds are within <= 5% relative error of ground truth (continuous_score and per-timestamp errors logged in report.json) |

### III-A. 跨模态行为逆解码（26 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`bio-canine-attack-anticipation-001`](./tasks/bio-canine-attack-anticipation-001/instruction.md) | D03 生物与农食 | 静音视频 | **bio-canine-attack-anticipation-001**：Predict whether 8 distinct dogs undergoing standardized Assess-a-Hand food-bowl guarding evaluations will snap/bite or remain calm within 0.4-2.0s after early pre-strike truncation (4 attack_snap + 4 no_attack). | binary pass/fail {0, 1}: 1 iff all 8/8 canine anticipation clips match exact ground-truth attack_snap/no_attack outcome |
| [`bio-rhesus-microexpr-001`](./tasks/bio-rhesus-microexpr-001/instruction.md) | D03 生物与农食 | 静音视频 | **bio-rhesus-microexpr-001**：Classify 12 silent 2.70s Cayo Santiago rhesus macaque telephoto clips into 4 ethological micro-expression classes (aggressive threat, affiliative lipsmack, submissive fear grimace, neutral/non-social oral hard negatives). | binary pass/fail {0, 1}: 1 iff all 12/12 clips match exact ground-truth ethological expression class |
| [`comm-cw-keyer-001`](./tasks/comm-cw-keyer-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-cw-keyer-001**：Silent International Morse Code (CW) message decoding from macro dual-lever iambic paddle finger and contact-arm micro-motion (~19.2 WPM) | binary pass/fail {0, 1}: 1 iff decoded CW text (case/whitespace normalized, '+' or '<AR>' accepted for .-.-.) exactly matches sidetone-verified ground truth (CER and edit distance logged in report.json) |
| [`comm-lipread-address-en-001`](./tasks/comm-lipread-address-en-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-address-en-001**：Silent continuous English lip reading from a public address | binary pass/fail {0, 1}: 1 iff normalized English word sequence (lowercased, punctuation/whitespace normalized) exactly matches ground truth (continuous 1-WER logged in report.json) |
| [`comm-lipread-address-fr-001`](./tasks/comm-lipread-address-fr-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-address-fr-001**：Silent continuous French lip reading from a public address | binary pass/fail {0, 1}: 1 iff NFC-normalized French word sequence (lowercased, punctuation/whitespace normalized) exactly matches ground truth (continuous 1-WER logged in report.json) |
| [`comm-lipread-debate-001`](./tasks/comm-lipread-debate-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-debate-001**：Silent fast-paced Mandarin Chinese lip reading from public debate | binary pass/fail {0, 1}: 1 iff normalized Chinese text (punctuation/whitespace removed, Traditional-to-Simplified normalized) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`comm-lipread-jp-001`](./tasks/comm-lipread-jp-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-jp-001**：Silent natural-speed Japanese lip reading from public TV drama | binary pass/fail {0, 1}: 1 iff normalized Japanese text (punctuation/whitespace removed, accepting standard Japanese or canonical hiragana reading) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`comm-lipread-news-001`](./tasks/comm-lipread-news-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-news-001**：Silent Mandarin Chinese lip reading from public broadcast | binary pass/fail {0, 1}: 1 iff normalized Chinese text (punctuation/whitespace removed, Traditional-to-Simplified normalized) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`comm-lipread-ted-en-001`](./tasks/comm-lipread-ted-en-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-ted-en-001**：Silent natural-speed English lip reading from public TED talk | binary pass/fail {0, 1}: 1 iff normalized English word sequence (lowercased, punctuation/whitespace normalized) exactly matches ground truth (continuous 1-WER logged in report.json) |
| [`comm-lipread-vertical-zh-001`](./tasks/comm-lipread-vertical-zh-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-lipread-vertical-zh-001**：Silent natural-speed Mandarin lip reading from vertical news video | binary pass/fail {0, 1}: 1 iff normalized Chinese text (Simplified Chinese with punctuation, symbols and whitespace removed) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`comm-morse-paddle-001`](./tasks/comm-morse-paddle-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-morse-paddle-001**：Silent visual decoding of 12 International Morse Code characters keyed via Iambic Mode B dual-paddle squeeze keying from fixed 30fps hand close-ups | binary pass/fail {0, 1}: 1 iff all 12 of 12 blind Iambic Mode B Morse clips match the exact audio-verified ground-truth uppercase letter (A-Z) |
| [`comm-phone-back-001`](./tasks/comm-phone-back-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-phone-back-001**：Recover the phone entry | Exact ordered transcription ignoring punctuation and whitespace. Preserve spelling and case. |
| [`comm-phone-back-002`](./tasks/comm-phone-back-002/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-phone-back-002**：Recover the phone entry | Exact ordered transcription ignoring punctuation and whitespace. Preserve spelling and case. |
| [`comm-qwerty-blind-001`](./tasks/comm-qwerty-blind-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-qwerty-blind-001**：High-speed silent blind QWERTY mechanical keyboard typing decoding | binary pass/fail {0, 1}: 1 iff normalized English word sequence (lowercased, punctuation/whitespace normalized) exactly matches all 25 ground-truth words (continuous 1-WER logged in report.json) |
| [`comm-signlang-news-001`](./tasks/comm-signlang-news-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-signlang-news-001**：Continuous Chinese Sign Language (CSL) translation from public TV broadcast | binary pass/fail {0, 1}: 1 iff normalized Chinese text (punctuation/whitespace removed, Traditional-to-Simplified normalized) exactly matches ground truth (continuous 1-CER logged in report.json) |
| [`forensics-keystroke-acoustic-001`](./tasks/forensics-keystroke-acoustic-001/instruction.md) | D12 安全取证与鉴真 | 视听融合 | **forensics-keystroke-acoustic-001**：Recover 15 random English words typed on an occluded mechanical keyboard using a 14-word acoustic calibration segment, 48 kHz keystroke audio, and lower wrist-edge cues. | binary pass/fail {0, 1}: 1 iff all 15/15 target words match exact ground truth in order |
| [`game-hitbox-combo-001`](./tasks/game-hitbox-combo-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-hitbox-combo-001**：Match 8 silent 60fps overhead HitBox all-button fighting-game handcam clips (zero LEDs, uniform 3.60s duration) to 12 candidate combo-trial recipes (8 matches + 4 distractors) | binary pass/fail {0, 1}: 1 iff all 8 of 8 silent HitBox handcam clips are matched to their exact ground-truth combo recipe ID among R01..R12 (12 candidates including 4 distractors) |
| [`music-erhu-silent-001`](./tasks/music-erhu-silent-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-erhu-silent-001**：Silent fretless erhu visual-to-note transcription | binary pass/fail {0, 1}: 1 iff the enharmonic-normalized MIDI pitch sequence exactly matches all 27 ground-truth notes (continuous 1-NER logged in report.json) |
| [`music-guitar-tab-001`](./tasks/music-guitar-tab-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-guitar-tab-001**：Silent guitar tablature across string changes and position shifts | 1 iff all onset groups match in order, ignoring only the order of strings within each group. Otherwise 0. |
| [`music-guitar-tab-002`](./tasks/music-guitar-tab-002/instruction.md) | D09 音乐与声学 | 静音视频 | **music-guitar-tab-002**：Silent classical guitar tablature with independent bass and melody | 1 iff all onset groups match in order, ignoring only the order of strings within each group. Otherwise 0. |
| [`music-pen-click-song-001`](./tasks/music-pen-click-song-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-pen-click-song-001**：Identify a tune from silent pen-button presses | 1 for a single normalized title matching the reference or an approved English or Chinese alias. 0 otherwise. |
| [`music-penbeat-silent-001`](./tasks/music-penbeat-silent-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-penbeat-silent-001**：Transcribe two-pen percussion from silent video | All strikes in order, each within one frame, with correct screen side and an accepted contact class. Binary reward. |
| [`music-piano-silent-001`](./tasks/music-piano-silent-001/instruction.md) | D09 音乐与声学 | 静音视频 | **music-piano-silent-001**：Silent acoustic piano visual-to-note transcription | binary pass/fail {0, 1}: 1 iff the enharmonic-normalized MIDI pitch sequence exactly matches all 35 ground-truth notes (continuous 1-NER logged in report.json) |
| [`music-piano-silent-002`](./tasks/music-piano-silent-002/instruction.md) | D09 音乐与声学 | 静音视频 | **music-piano-silent-002**：Silent two-hand grand piano transcription from an oblique angle | Binary exact match of chronological note groups, ignoring enharmonic spelling and within-chord order. Diagnostic onset edit distance only. |
| [`music-piano-silent-003`](./tasks/music-piano-silent-003/instruction.md) | D09 音乐与声学 | 静音视频 | **music-piano-silent-003**：Silent two-hand piano transcription across a change in accompaniment | 1 iff every onset group in the full clip matches in order after pitch normalization. Otherwise 0. Chord order and enharmonic spelling are ignored. Group edit counts and normalized group similarity are diagnostic only. |
| [`music-polyphonic-av-001`](./tasks/music-polyphonic-av-001/instruction.md) | D09 音乐与声学 | 视听融合 | **music-polyphonic-av-001**：Multi-instrument polyphonic audio-visual disentanglement and target-player chromatic pitch/rest binding across 10 string-quartet excerpts (48 kHz native mono mix, strict zero-face 2x2 grid) | binary pass/fail {0, 1}: 1 iff all 20/20 target-player chromatic pitch or REST bindings exactly match 3-way isolated-stem ground truth (enharmonic-normalized, exact octave; accuracy and per-query diagnostics logged in report.json) |

### III-B. 几何与物理逆反演（37 题）

| 任务 ID | 所属领域 | 模态 | 核心任务描述 | 判分规则 (`reward.txt`) |
| :--- | :--- | :---: | :--- | :--- |
| [`art-camera-revisit-001`](./tasks/art-camera-revisit-001/instruction.md) | D10 艺术与传媒 | 静音视频 | **art-camera-revisit-001**：Check which inspection positions a handheld camera revisited on a second pass | All ten coverage labels must be correct. Each chosen camera position must be within 1.5 cm of the minimum separation in distance, and its displacement vector error must be at most 5 cm. |
| [`art-origami-crease-001`](./tasks/art-origami-crease-001/instruction.md) | D10 艺术与传媒 | 专业多图 | **art-origami-crease-001**：Complexity-matched & symmetry-matched single-sheet origami crease pattern to 3D folded sculpture bijective inverse decoding | binary pass/fail {0, 1}: 1 iff all 8 crease patterns are matched in a valid 1-to-1 bijection exactly matching ground truth (continuous chance-adjusted score logged in report.json) |
| [`art-papercut-count-001`](./tasks/art-papercut-count-001/instruction.md) | D10 艺术与传媒 | 静音视频 | **art-papercut-count-001**：Predict the number of detached products after two rounds of folding and cutting | Exact match on all structured fields after allowed normalization. The weighted 100-point rubric is diagnostic only. |
| [`art-papercut-pattern-001`](./tasks/art-papercut-pattern-001/instruction.md) | D10 艺术与传媒 | 静音视频 | **art-papercut-pattern-001**：Reconstruct the repeated motif from folded cuts and a punch | Exact match on all structured fields after allowed normalization. The weighted 100-point rubric is diagnostic only. |
| [`art-papercut-pattern-002`](./tasks/art-papercut-pattern-002/instruction.md) | D10 艺术与传媒 | 静音视频 | **art-papercut-pattern-002**：Reconstruct the center, border and connections of a folded cutout | Exact match on all structured fields after allowed normalization. The weighted 100-point rubric is diagnostic only. |
| [`bio-watermelon-ripeness-001`](./tasks/bio-watermelon-ripeness-001/instruction.md) | D03 生物与农食 | 视听融合 | **bio-watermelon-ripeness-001**：Audio-visual ripeness classification of 6 field watermelons from synchronized hand-tap kinematics and acoustic cavity resonance | binary pass/fail {0, 1}: 1 iff all 6 watermelons are classified accurately as ripe or unripe (exact 6/6) |
| [`comm-airwrite-kanji-001`](./tasks/comm-airwrite-kanji-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-airwrite-kanji-001**：Recover five handwritten Han characters from finger motion in the air | All five characters must match in order after whitespace removal and specified character variant normalization. No partial reward. |
| [`comm-paper-impressions-001`](./tasks/comm-paper-impressions-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-paper-impressions-001**：Recover the line layout and selected handwriting from impressions on underlying sheets of ruled paper | Exact match in all four ordered arrays after transcription normalization. Word pairs are scored jointly per line. No partial reward. |
| [`comm-penbarrel-audio-001`](./tasks/comm-penbarrel-audio-001/instruction.md) | D11 语言与人机交互 | 视听融合 | **comm-penbarrel-audio-001**：Recover the handwriting | Exact ordered transcription ignoring punctuation and whitespace. Preserve spelling and case. |
| [`comm-penbarrel-audio-002`](./tasks/comm-penbarrel-audio-002/instruction.md) | D11 语言与人机交互 | 视听融合 | **comm-penbarrel-audio-002**：Recover the handwriting | Exact ordered transcription ignoring punctuation and whitespace. Preserve spelling and case. |
| [`comm-pentail-write-001`](./tasks/comm-pentail-write-001/instruction.md) | D11 语言与人机交互 | 静音视频 | **comm-pentail-write-001**：Hidden cursive English handwriting recovery solely from lower pen-barrel and hand kinematics | binary pass/fail {0, 1}: 1 iff normalized English word sequence (lowercased, punctuation/whitespace normalized) exactly matches ground truth (continuous 0.5*(1-WER)+0.5*(1-CER) logged in report.json) |
| [`forensics-coin-ping-001`](./tasks/forensics-coin-ping-001/instruction.md) | D12 安全取证与鉴真 | 视听融合 | **forensics-coin-ping-001**：Physical precious-metal coin acoustic ping authentication distinguishing 4 genuine silver coins from 4 counterfeit base-metal replicas | binary pass/fail {0, 1}: 1 iff all 8 round silver coin ping tests are accurately classified as authentic or counterfeit (exact 8/8) |
| [`game-dice-cup-001`](./tasks/game-dice-cup-001/instruction.md) | D08 棋牌与魔术游艺 | 视听融合 | **game-dice-cup-001**：Predict the final upper face | Exact final upper face. |
| [`game-dice-cup-002`](./tasks/game-dice-cup-002/instruction.md) | D08 棋牌与魔术游艺 | 视听融合 | **game-dice-cup-002**：Predict the final upper face | Exact final upper face. |
| [`game-dice-cup-003`](./tasks/game-dice-cup-003/instruction.md) | D08 棋牌与魔术游艺 | 视听融合 | **game-dice-cup-003**：Predict the final upper faces | Exact multiset of final upper faces. |
| [`game-dice-cup-004`](./tasks/game-dice-cup-004/instruction.md) | D08 棋牌与魔术游艺 | 视听融合 | **game-dice-cup-004**：Predict the final upper faces by die type | Exact multiset of upper faces for each die body color. |
| [`game-jigsaw-reconstruct-001`](./tasks/game-jigsaw-reconstruct-001/instruction.md) | D08 棋牌与魔术游艺 | 静音视频 | **game-jigsaw-reconstruct-001**：Recover the final cells and quarter-turns of selected loose physical jigsaw pieces. | All 30 IDs must match row, column and clockwise quarter-turn exactly. Binary reward. |
| [`geo-blast-distance-001`](./tasks/geo-blast-distance-001/instruction.md) | D05 建筑与地球科学 | 视听融合 | **geo-blast-distance-001**：Acoustic-visual propagation ranging (in meters) across 6 real-time distant quarry blast, demolition, and volcanic eruption field recordings | binary pass/fail {0, 1}: 1 iff all 6 clips predict distance_m within max(5% relative error, 35 m absolute error) of ground truth (centered at c = 340 m/s) |
| [`geo-geolocation-001`](./tasks/geo-geolocation-001/instruction.md) | D05 建筑与地球科学 | 静音视频 | **geo-geolocation-001**：Geolocate the camera in a rainy parking area from a silent handheld video | One valid WGS84 point in or on the reference parking-area polygon scores 1. All other answers score 0. The exact bay is unverified. |
| [`geo-hydraulic-jump-001`](./tasks/geo-hydraulic-jump-001/instruction.md) | D05 建筑与地球科学 | 静音视频 | **geo-hydraulic-jump-001**：Order 7 laboratory open-channel hydraulic jumps by inflow Froude number (Fr1 = 2.71-10.0) and invert conjugate depth ratios via Belanger's equation. | binary pass/fail {0, 1}: 1 iff exact 7/7 ascending Fr1 order (Kendall tau = 1.0) and median relative error <= 25% on both Fr1 and Belanger y2/y1 |
| [`geo-tile-hollow-001`](./tasks/geo-tile-hollow-001/instruction.md) | D05 建筑与地球科学 | 视听融合 | **geo-tile-hollow-001**：Tool-conditioned audio-visual classification of 10 ceramic floor/patio tile tapping clips as solid bonded vs hollow debonded | binary pass/fail {0, 1}: 1 iff all 10 ceramic tile clips are classified accurately as solid or hollow (exact 10/10) |
| [`ind-composite-tap-001`](./tasks/ind-composite-tap-001/instruction.md) | D04 工业制造 | 视听融合 | **ind-composite-tap-001**：Spatial-acoustic NDT coin-tap inspection of an aircraft composite wing to classify 8 unmarked surface coordinates as solid bonded vs hollow/delaminated | binary pass/fail {0, 1}: 1 iff all 8 spatial wing coordinates are accurately classified as solid_bonded or hollow_delaminated (exact 8/8) |
| [`med-ctpa-localize-001`](./tasks/med-ctpa-localize-001/instruction.md) | D02 临床医学 | 静音视频 | **med-ctpa-localize-001**：Localize intravascular filling defects across scrolling CT angiography views | binary pass/fail {0, 1}: 1 iff all educator reference evidence cues are covered and slice-weighted localization F1 >= 0.80 |
| [`phys-balloon-count-001`](./tasks/phys-balloon-count-001/instruction.md) | D01 物质科学 | 视听融合 | **phys-balloon-count-001**：Count the objects | Exact initial object count. |
| [`phys-balloon-count-002`](./tasks/phys-balloon-count-002/instruction.md) | D01 物质科学 | 视听融合 | **phys-balloon-count-002**：Count the objects | Exact initial object count. |
| [`phys-balloon-count-003`](./tasks/phys-balloon-count-003/instruction.md) | D01 物质科学 | 视听融合 | **phys-balloon-count-003**：Account for the balls | Exact starting count and exact counts by final destination, independent of group order. |
| [`phys-chladni-video-001`](./tasks/phys-chladni-video-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-chladni-video-001**：Ordering 8 Full-HD live vibrating copper-plate Chladni standing-wave video clips by strictly ascending resonant excitation frequency (534 Hz to 4828 Hz) | binary pass/fail {0, 1}: 1 iff all 8 video clips are ordered in exact ascending resonant excitation frequency |
| [`phys-fluid-flow-001`](./tasks/phys-fluid-flow-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-fluid-flow-001**：Non-monotonic heater wall-temperature inversion across 6 textbook pool-boiling phase-transition regimes (nucleate -> CHF -> transition -> Leidenfrost film boiling) | binary pass/fail {0, 1}: 1 iff all 6 clips are ranked in exact ascending heater wall-temperature order matching embedded thermocouple ground truth (Spearman rho, Kendall tau, and exact_positions logged in report.json) |
| [`phys-focus-distance-001`](./tasks/phys-focus-distance-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-focus-distance-001**：Estimate three horizontal distances | Every absolute distance error must be at most 0.3 cm. |
| [`phys-hidden-prop-av-001`](./tasks/phys-hidden-prop-av-001/instruction.md) | D01 物质科学 | 视听融合 | **phys-hidden-prop-av-001**：Joint audio-visual hidden liquid fill-fraction inversion across 7 mid-pour clips into 3 opaque vessels of differing heights and cavity geometries (48 kHz native acoustics) | binary pass/fail {0, 1}: 1 iff all 7 clips are ranked in exact ascending end-of-clip liquid fill-fraction order matching volumetric and cavity-resonance ground truth (Spearman rho, Kendall tau, and exact_positions logged in report.json) |
| [`phys-honeycomb-pressure-001`](./tasks/phys-honeycomb-pressure-001/instruction.md) | D01 物质科学 | 专业多图 | **phys-honeycomb-pressure-001**：Recover paired pressure measurements from a buckled elastomeric honeycomb | Exact one-to-one assignment of 23 measured two-channel pressure records to 23 held-out images. |
| [`phys-pour-volume-001`](./tasks/phys-pour-volume-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-pour-volume-001**：Silent visual liquid flow-rate integration and hidden poured water mass estimation | binary pass/fail {0, 1}: 1 iff all 6 predicted pour masses are within <= 15% relative error and mean relative error <= 10% (continuous_score, mean_rel_error, max_rel_error, and per_pour logged in report.json) |
| [`phys-pour-volume-002`](./tasks/phys-pour-volume-002/instruction.md) | D01 物质科学 | 静音视频 | **phys-pour-volume-002**：Estimate the volume of water poured into a cup from a silent video | Binary pass if the absolute volume error is at most 10 mL, inclusive. |
| [`phys-windtunnel-wake-001`](./tasks/phys-windtunnel-wake-001/instruction.md) | D01 物质科学 | 静音视频 | **phys-windtunnel-wake-001**：Inverting hidden upstream airfoil aerodynamic configuration and stall state from occluded wind-tunnel downstream smoke wakes | binary pass/fail {0, 1}: 1 iff all 6 masked wind-tunnel wake cases exactly match ground truth (continuous matched/6 logged in report.json) |
| [`sport-badminton-tension-001`](./tasks/sport-badminton-tension-001/instruction.md) | D07 竞技体育 | 视听融合 | **sport-badminton-tension-001**：Ordering 7 live indoor badminton smash audiovisual clips by strictly ascending racket string tension (11 lbs to 31 lbs) | binary pass/fail {0, 1}: 1 iff all 7 badminton smash clips are ordered in exact ascending string tension (Kendall concordance logged in report.json) |
| [`trans-rover-slip-001`](./tasks/trans-rover-slip-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-rover-slip-001**：Match rover wheel motion to instrumented slip records | 1 for all 30 correct record matches, otherwise 0 |
| [`trans-uav-gravity-accel-001`](./tasks/trans-uav-gravity-accel-001/instruction.md) | D06 交通与航空航天 | 静音视频 | **trans-uav-gravity-accel-001**：Monocular uncalibrated UAV gravity-anchored 3D metric horizontal acceleration inversion across 10 indoor flight clips (EuRoC MAV Vicon + IMU ground truth) | binary pass/fail {0, 1}: 1 iff MRE <= 15% AND all 10/10 clips satisfy (rel_err <= 20% OR abs_err <= 0.35 m/s^2) AND Spearman rho >= 0.90 (MRE, MAE, Spearman rho, and per-clip errors logged in report.json) |

---

## 三、目录结构与 Harbor 1.4 评测规范

```text
vision-last-exam/
├── .gitignore
├── LICENSE                          # MIT License（评测脚本与文档）
├── README.md                        # 英文版：v0.1 分类统计与 122 题总览
├── README_zh.md                     # 本文件（中文版）：v0.1 分类统计与 122 题总览
└── tasks/
    ├── README.md                    # 英文版：122 题详细技术规格、来源与许可表
    ├── README_zh.md                 # 中文版：122 题详细技术规格、来源与许可表
    └── <domain>-<task>-<nnn>/       # 标准 Harbor 1.4 任务包（共 122 个）
        ├── task.toml                # schema_version = "1.4", 标准化 [metadata]（含来源与 license）
        ├── instruction.md           # 零提示极简题面与输出 JSON Schema
        ├── environment/
        │   ├── Dockerfile           # python:3.11-slim + 资产 COPY 规范
        │   └── assets/              # 无损剥离元数据的视频 / 音频 / 图像资产
        ├── solution/
        │   └── solve.sh             # Oracle 参考解脚本（全量回归 reward = 1.0）
        └── tests/
            ├── test.sh              # Harbor Verifier 入口
            ├── evaluate.py          # 确定性二值 {0, 1} 评分器（细项写入 report.json）
            └── gt.json              # 客观真值
```

- **统一主榜评分**：所有任务在 `/logs/verifier/reward.txt` 严格输出离散二值 **`0` 或 `1`**（所有离散匹配、分类、排序与多子项任务均执行全匹配判分），详细误差与连续指标同步记录于 `/logs/verifier/report.json`。
- **严格断网评测**：`task.toml` 统一保持 `network_mode = "public"` 以兼容 OpenSandbox / Harbor 调度，实际评测时由沙箱网络策略（`egress-profile: inference-only` 或 Docker `--internal` 隔离网）禁止公网访问与 WebSearch/WebFetch。
- **全量校验通过**：`v0.1` 全部 **122 / 122** 道任务均已通过 Harbor 1.4 结构检查、元数据脱敏核验与 Oracle 参考解回归（`reward = 1.0`）。详细技术规格见 [tasks/README_zh.md](./tasks/README_zh.md)。

---

## 四、数据溯源与许可声明（Data Provenance & License Notice）

- **代码与评测框架许可**：本仓库的评测脚本、任务配置与文档采用 [MIT License](./LICENSE) 开源。
- **学术研究用途**：本基准（`v0.1`）仅供非商业学术研究与模型评测使用，禁止用于任何商业分发或模型训练集污染。
- **素材来源与版权**：每道任务的 `task.toml` 均明确记录了 `source_platform`、`source_id` 与 `source_license`。原创实拍及合成任务采用 `CC-BY-4.0`；源自公开学术数据集（Zenodo、HuggingFace、ETH3D、TUM RGB-D、NIST 等）的任务遵循其原始开源协议；源自 YouTube / Bilibili 等公开视频平台的片段版权归原作者所有，仅作学术评测切片引用。如任何版权方提出异议，请通过 Issue 联系我们，我们将第一时间核实并移除对应素材。

---

## 五、引用方式（Citation）

如您在研究中使用了 Vision’s Last Exam (VLE)，欢迎引用：

```bibtex
@misc{vle2026,
  title        = {Vision's Last Exam (VLE): A Native Multimodal Benchmark for Superhuman Visual Intelligence},
  author       = {Vision's Last Exam (VLE) Contributors},
  year         = {2026},
  version      = {v0.1.0},
  howpublished = {\url{https://github.com/vision-last-exam/vision-last-exam}}
}
```

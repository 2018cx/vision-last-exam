<div align="center">

<h1>Vision's Last Exam</h1>

<p><strong>Can frontier models see, track and decode what trained observers miss?</strong></p>

<p>
  English | <a href="README_zh.md">中文</a> &nbsp;·&nbsp;
  <a href="https://vision-last-exam.github.io/">Project Page &amp; Live Demo</a> &nbsp;·&nbsp;
  <a href="https://vision-last-exam.github.io/#results">Leaderboard</a> &nbsp;·&nbsp;
  <a href="tasks/README.md">Task Suite (122)</a> &nbsp;·&nbsp;
  <a href="https://harborframework.com/">Harbor 1.4</a>
</p>

<img src="media/overview.png" width="96%" alt="Vision's Last Exam overview: 122 native multimodal tasks across 12 domains and 3 visual capabilities (33 Micro-Perception, 25 Hyper-Capacity, 64 Super-Decoding)">

</div>

**Vision's Last Exam (VLE)** is a native multimodal benchmark testing whether frontier coding and multimodal agents can achieve **Superhuman Visual Intelligence**—detecting subtle spatiotemporal signals, tracking high-capacity motion, and inferring hidden causes and states from visible clues where even trained human observers fail.

Release `v0.1` packages **122 standardized [Harbor 1.4](https://harborframework.com/) tasks** spanning **12 domains** (**77** silent videos with audio physically stripped, **30** synchronized audio-visual recordings, and **15** specialized multi-image suites). Every task is grounded in 100% objective measurements (physical sensors, precision scales, clinical diagnoses, industrial pixel masks, DNA barcoding, native acoustics, or unedited live captures), scored with a strict binary `{0, 1}` verifier, and backed by verified `oracle` solutions (**122 / 122** pass) and privacy-by-design framing (**108** strict zero-face, **11** public-media exceptions, **3** physiological signal tasks).

## Main Results

We evaluate **6 frontier models** across all **122 tasks** under a shared **High-effort, strictly airgapped** setting (`web_search = 0`). Scores report **pass rate (%)** with binary `{0, 1}` grading (timeouts count as `0`). Best score per column is in **bold**. See the [interactive leaderboard](https://vision-last-exam.github.io/#results) for live updates.

| Model | Effort | Overall (122) | Micro-Perception (33) | Hyper-Capacity (25) | Super-Decoding (64) |
| :--- | :---: | ---: | ---: | ---: | ---: |
| **GPT-6.3 Astra** | High | **34.4** | **39.4** | **28.0** | **34.4** |
| **GPT-6.1 Sol** | High | 18.9 | 27.3 | 12.0 | 17.2 |
| **DeepSeek-V4.1-1214** | High | 18.0 | 33.3 | 8.0 | 14.1 |
| **MiniMax-M4** | High | 11.5 | 21.2 | 8.0 | 7.8 |
| **Claude-Opus-5-6**\* | High | 9.8\* | 15.2 | 0.0 | 10.9 |
| **GPT-5.6 Sol** | High | 9.8 | 15.2 | 8.0 | 7.8 |

> \* **Note on Claude-Opus-5-6:** `80 / 122` tasks hit the 90-minute timeout (counted as `0`). Full API/proxy logs were audited and confirmed zero API, rate-limit, or infrastructure errors; timeouts stem strictly from low token efficiency and excessive per-turn thinking latency under `High` effort (pass rate on the `42` tasks completed in time is `28.6%`, `12 / 42`).

**Key Findings:**

- **Large frontier headroom:** Even the leading model (**GPT-6.3 Astra**) solves only **34.4%** of VLE, while the other five score **9.8%–18.9%**, leaving nearly two-thirds of the benchmark unsolved.
- **Steep drop on Hyper-Capacity & Super-Decoding:** Non-leading models drop sharply from **Micro-Perception** (15.2%–33.3%) to **Hyper-Capacity** (0.0%–12.0%) and **Super-Decoding** (7.8%–17.2%), whereas **GPT-6.3 Astra** separates itself by sustaining **28.0%** on Hyper-Capacity and **34.4%** on Super-Decoding.

## Benchmark Overview

VLE organizes its **122 tasks** along **3 visual capabilities (6 subcategories)** and **12 real-world domains**:

### Visual Capabilities (3 L1 × 6 L2)

| Capability (L1) | Subcategory (L2) | Tasks | Silent Video | Audio-Visual | Multi-Image |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **I. Micro-Perception** | I-A · Subtle Temporal Modulation | **15** | 9 | 6 | 0 |
|  | I-B · Subtle Spatial & Optical Cues | **18** | 6 | 0 | 12 |
| *Subtotal (I)* | | **33** | 15 | 6 | 12 |
| **II. Hyper-Capacity** | II-A · High-Density Discrete Identity Tracking | **11** | 10 | 1 | 0 |
|  | II-B · High-Speed Continuous Physical State Tracking | **14** | 8 | 6 | 0 |
| *Subtotal (II)* | | **25** | 18 | 7 | 0 |
| **III. Super-Decoding** | III-A · Cross-Modal Action Inverse Decoding | **26** | 23 | 3 | 0 |
|  | III-B · Geometric & Physical Inverse Decoding | **38** | 21 | 14 | 3 |
| *Subtotal (III)* | | **64** | 44 | 17 | 3 |
| **Total** | **6 Subcategories** | **122** | **77** | **30** | **15** |

### Domain Coverage (12 Domains · `{domain}-{task}-{nnn}`)

| Domain | Prefix | Tasks | Share | Silent Video | Audio-Visual | Multi-Image |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Physical sciences** | `phys-*` | **13** | 10.7% | 8 | 4 | 1 |
| **Medicine** | `med-*` | **11** | 9.0% | 6 | 1 | 4 |
| **Biology** | `bio-*` | **8** | 6.6% | 4 | 3 | 1 |
| **Industry** | `ind-*` | **8** | 6.6% | 1 | 5 | 2 |
| **Earth & architecture** | `geo-*` | **10** | 8.2% | 4 | 2 | 4 |
| **Transport & aerospace** | `trans-*` | **10** | 8.2% | 10 | 0 | 0 |
| **Sports** | `sport-*` | **5** | 4.1% | 3 | 2 | 0 |
| **Games & puzzles** | `game-*` | **14** | 11.5% | 10 | 4 | 0 |
| **Music & acoustics** | `music-*` | **12** | 9.8% | 11 | 1 | 0 |
| **Arts & media** | `art-*` | **7** | 5.7% | 4 | 2 | 1 |
| **Language & HCI** | `comm-*` | **18** | 14.8% | 16 | 2 | 0 |
| **Forensics** | `forensics-*` | **6** | 4.9% | 0 | 4 | 2 |
| **Total** | **12 Domains** | **122** | **100.0%** | **77** | **30** | **15** |

## Repository Layout & Quick Start

```text
vision-last-exam/
├── LICENSE                      MIT License (evaluation scripts & documentation)
├── README.md / README_zh.md     Bilingual benchmark overview & results
├── media/overview.png           Benchmark hero overview figure
└── tasks/                       122 standardized Harbor 1.4 tasks (<domain>-<task>-<nnn>/)
    ├── README.md / README_zh.md Detailed technical specs, provenance & licenses
    └── <domain>-<task>-<nnn>/
        ├── task.toml            Harbor 1.4 manifest (domain, taxonomy, source_id, source_license)
        ├── instruction.md       Zero-hint prompt & exact /workspace/answer.json schema
        ├── environment/         Dockerfile (python:3.11-slim) + sanitized assets -> /workspace/
        ├── solution/solve.sh    Verified Oracle reference solution (122/122 reward = 1)
        └── tests/               test.sh, deterministic binary evaluate.py, objective gt.json
```

All tasks follow the standard [Harbor 1.4](https://harborframework.com/) contract and can be verified locally with Docker:

```bash
# Verify a single task with the Oracle reference solution (no model API required)
harbor trial start -p tasks/med-brain-mri-tumor-001 -a oracle

# Verify all 122 tasks
harbor run -p tasks/ -a oracle -n 4
```

- **Strict Binary Grading:** Every verifier writes discrete `0` or `1` to `/logs/verifier/reward.txt` (exact all-items pass for matching, classification, ordering, and multi-item tasks) and logs continuous diagnostics to `/logs/verifier/report.json`.
- **Airgapped Evaluation:** `task.toml` keeps `network_mode = "public"` for Harbor/OpenSandbox scheduling compatibility; benchmark evaluations run under strict network isolation (`egress-profile: inference-only` or Docker `--internal`) with web search/fetch disabled.

## Task List (122 Tasks)

Browse by capability subcategory below, or see [tasks/README.md](tasks/README.md) for complete media specs, privacy policies, and provenance.

<details>
<summary><strong>I-A · Subtle Temporal Modulation</strong> (15 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`art-av-desync-001`](tasks/art-av-desync-001/instruction.md) | Arts & media | Audio-Visual | Sub-second audiovisual desynchronization calibration (exact signed millisecond audio offset) across 6 studio-lit mechanical keystroke clips in a single unified video |
| [`bio-canine-attack-anticipation-001`](tasks/bio-canine-attack-anticipation-001/instruction.md) | Biology | Silent Video | Predict whether 8 distinct dogs undergoing standardized Assess-a-Hand food-bowl guarding evaluations will snap/bite or remain calm within 0.4-2.0s after early pre-strike truncation (4 attack_snap + 4 no_attack). |
| [`bio-rhesus-microexpr-001`](tasks/bio-rhesus-microexpr-001/instruction.md) | Biology | Silent Video | Classify 12 silent 2.70s Cayo Santiago rhesus macaque telephoto clips into 4 ethological micro-expression classes (aggressive threat, affiliative lipsmack, submissive fear grimace, neutral/non-social oral hard negatives). |
| [`forensics-av-forgery-001`](tasks/forensics-av-forgery-001/instruction.md) | Forensics | Audio-Visual | Audio-visual phoneme-viseme forensic authentication across 8 studio clips (4 authentic vs 4 same-speaker studio dubbing forgeries) |
| [`forensics-foley-mismatch-001`](tasks/forensics-foley-mismatch-001/instruction.md) | Forensics | Audio-Visual | Distinguish authentic synchronous object sounds from onset-aligned mismatched-material Foley swaps across 10 studio macro clips. |
| [`ind-machine-fault-av-001`](tasks/ind-machine-fault-av-001/instruction.md) | Industry | Audio-Visual | Audio-visual mechanical fault diagnosis from open-engine-bay 48 kHz real-camera footage with matched post-repair normal controls |
| [`ind-mig-welding-001`](tasks/ind-mig-welding-001/instruction.md) | Industry | Audio-Visual | Audio-visual GMAW (MIG) welding arc diagnostics classifying 8 meter-cropped live welds across three instrumented arc-voltage regimes |
| [`med-cardiac-mri-001`](tasks/med-cardiac-mri-001/instruction.md) | Medicine | Silent Video | Blind clinical 5-class cardiac pathology diagnosis across 10 anonymized hospital 4D short-axis Cardiac Cine MRI videos (MICCAI ACDC) |
| [`med-ecg-auscultation-001`](tasks/med-ecg-auscultation-001/instruction.md) | Medicine | Audio-Visual | Joint cardiac rhythm classification and anatomical contraction-to-auscultation heart-sound physiological phase synchronization verification (surface ECG waveform occluded) across 8 clinical simulation clips |
| [`med-respiration-rate-001`](tasks/med-respiration-rate-001/instruction.md) | Medicine | Silent Video | Count visible breaths during one minute of quiet sitting |
| [`med-rppg-recovery-001`](tasks/med-rppg-recovery-001/instruction.md) | Medicine | Silent Video | Estimate six chest-strap heart rate averages from moving facial video during active recovery |
| [`med-rppg-seated-001`](tasks/med-rppg-seated-001/instruction.md) | Medicine | Silent Video | Estimate three chest-strap heart rate averages from a seated speaker in motion |
| [`music-guitar-rollingshutter-001`](tasks/music-guitar-rollingshutter-001/instruction.md) | Music & acoustics | Silent Video | Silent guitar pitch sequence transcription from rolling-shutter string standing waves |
| [`phys-tempnoise-read-001`](tasks/phys-tempnoise-read-001/instruction.md) | Physical sciences | Silent Video | Reading a 6-character alphanumeric code hidden in kinetic-coherence dynamic white noise |
| [`sport-tt-spin-001`](tasks/sport-tt-spin-001/instruction.md) | Sports | Silent Video | Deceptive table tennis serve spin prediction (topspin vs backspin) across eight normal-speed serves |

</details>

<details>
<summary><strong>I-B · Subtle Spatial & Optical Cues</strong> (18 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`bio-bioscan-cryptic-001`](tasks/bio-bioscan-cryptic-001/instruction.md) | Biology | Multi-Image | Few-shot DNA-barcoded cryptic insect species microscopic ultra-fine-grained discrimination |
| [`forensics-ballistics-match-001`](tasks/forensics-ballistics-match-001/instruction.md) | Forensics | Multi-Image | Forensic firearm attribution of 12 randomly rotated, headstamp-masked cartridge case breech-face reflectance microscopy images under ring and oblique side illumination against 4 same-model reference firearms |
| [`forensics-forensic-splicing-001`](tasks/forensics-forensic-splicing-001/instruction.md) | Forensics | Multi-Image | Superhuman forensic localization of subtle (1.5%-7.2% area) digitally spliced structures and roads across 9 overhead 1024x1024 satellite photographs |
| [`geo-disaster-damage-001`](tasks/geo-disaster-damage-001/instruction.md) | Earth & architecture | Multi-Image | Assess pre/post-disaster Maxar satellite imagery pairs for 12 target buildings across 4 FEMA ordinal damage severity levels (no-damage, minor-damage, major-damage, destroyed). |
| [`geo-geoloc-dslr-001`](tasks/geo-geoloc-dslr-001/instruction.md) | Earth & architecture | Multi-Image | Zero-text, zero-landmark global geological and terrain geolocation from 5 EXIF-stripped 2048px original DSLR photographs across 5 continents |
| [`geo-geolocation-001`](tasks/geo-geolocation-001/instruction.md) | Earth & architecture | Silent Video | Geolocate the camera in a rainy parking area from a silent handheld video |
| [`geo-petrography-xpl-001`](tasks/geo-petrography-xpl-001/instruction.md) | Earth & architecture | Multi-Image | Cross-polarized (XPL) microscope eyepiece localization and stage-rotation recovery against plane-polarized (PPL) rock thin-section overviews |
| [`ind-mvtec-defect-001`](tasks/ind-mvtec-defect-001/instruction.md) | Industry | Multi-Image | High-resolution 1024x1024 industrial macro inspection and sub-millimeter defect localization on multi-core cables and TO-92 transistors (MVTec AD) |
| [`ind-pcb-defect-001`](tasks/ind-pcb-defect-001/instruction.md) | Industry | Multi-Image | Ultra-high-resolution industrial PCB micro-defect classification and pixel localization across 6 factory circuit boards (~6-7 MP macro photography) |
| [`ind-solder-reflow-001`](tasks/ind-solder-reflow-001/instruction.md) | Industry | Silent Video | High-magnification Keyence VHX-7000 optical microscopy diagnosis of 10 SMT/through-hole micro-soldering & reflow defect clips across gull-wing, QFN, and through-hole packages |
| [`med-brain-mri-tumor-001`](tasks/med-brain-mri-tumor-001/instruction.md) | Medicine | Multi-Image | Classify 12 multi-plane clinical brain MRI slices across glioma, meningioma, pituitary tumor, and normal controls. |
| [`med-chest-xray-001`](tasks/med-chest-xray-001/instruction.md) | Medicine | Multi-Image | Classify 12 high-resolution clinical chest radiographs into bacterial pneumonia, viral pneumonia, or normal. |
| [`med-ctpa-localize-001`](tasks/med-ctpa-localize-001/instruction.md) | Medicine | Silent Video | Localize intravascular filling defects across scrolling CT angiography views |
| [`med-dermoscopy-lesion-001`](tasks/med-dermoscopy-lesion-001/instruction.md) | Medicine | Multi-Image | Blind clinical 6-class dermoscopy skin lesion pathology diagnosis across 12 standardized cases |
| [`med-fundus-dr-001`](tasks/med-fundus-dr-001/instruction.md) | Medicine | Multi-Image | Blind clinical 5-grade Diabetic Retinopathy staging across 10 balanced retinal fundus photographs |
| [`trans-superzoom-text-001`](tasks/trans-superzoom-text-001/instruction.md) | Transport & aerospace | Silent Video | Extreme-distance low-pixel multi-frame super-resolution text recovery |
| [`trans-superzoom-text-002`](tasks/trans-superzoom-text-002/instruction.md) | Transport & aerospace | Silent Video | Multi-frame registration recovery from a distant light airplane |
| [`trans-superzoom-text-003`](tasks/trans-superzoom-text-003/instruction.md) | Transport & aerospace | Silent Video | Multi-frame registration recovery from a distant glider |

</details>

<details>
<summary><strong>II-A · High-Density Discrete Identity Tracking</strong> (11 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`bio-bird-source-001`](tasks/bio-bird-source-001/instruction.md) | Biology | Audio-Visual | Bind 12 specified avian vocalization events in a 30-second outdoor video of two conspecific black crows to the exact calling individual (left or right). |
| [`bio-cell-tracking-001`](tasks/bio-cell-tracking-001/instruction.md) | Biology | Silent Video | Continuous live-cell migration tracking of 6 deforming U373 glioblastoma cells across 115 phase-contrast microscopy frames |
| [`bio-shoal-align-001`](tasks/bio-shoal-align-001/instruction.md) | Biology | Silent Video | Align a moving shoal across two unsynchronized edits of a dual-camera recording |
| [`game-15puzzle-blind-001`](tasks/game-15puzzle-blind-001/instruction.md) | Games & puzzles | Silent Video | Ultra-high-speed 15-Puzzle blind discrete sliding tile state tracking |
| [`game-15puzzle-rapid-001`](tasks/game-15puzzle-rapid-001/instruction.md) | Games & puzzles | Silent Video | Blind tracking of a rapidly manipulated physical 15-puzzle |
| [`game-card-position-001`](tasks/game-card-position-001/instruction.md) | Games & puzzles | Silent Video | Track a card through the shuffle |
| [`game-card-position-002`](tasks/game-card-position-002/instruction.md) | Games & puzzles | Silent Video | Track a card through the shuffle |
| [`game-card-shuffle-001`](tasks/game-card-shuffle-001/instruction.md) | Games & puzzles | Silent Video | Full-deck playing card shuffle identity tracking |
| [`game-mahjong-shuffle-001`](tasks/game-mahjong-shuffle-001/instruction.md) | Games & puzzles | Silent Video | Full-set 136-tile manual mahjong shuffle identity tracking |
| [`game-rubik-blind-001`](tasks/game-rubik-blind-001/instruction.md) | Games & puzzles | Silent Video | 3D non-Abelian Rubik's cube blind state tracking with 100% cube-body occlusion (hands-only kinematic tracking) |
| [`med-ultrasound-lesion-001`](tasks/med-ultrasound-lesion-001/instruction.md) | Medicine | Silent Video | Dynamic uterine fibroid lesion bounding-box tracking across 4 real hospital pelvic ultrasound video sweeps (768x576) |

</details>

<details>
<summary><strong>II-B · High-Speed Continuous Physical State Tracking</strong> (14 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`game-dice-cup-001`](tasks/game-dice-cup-001/instruction.md) | Games & puzzles | Audio-Visual | Predict the final upper face |
| [`game-dice-cup-002`](tasks/game-dice-cup-002/instruction.md) | Games & puzzles | Audio-Visual | Predict the final upper face |
| [`game-dice-cup-003`](tasks/game-dice-cup-003/instruction.md) | Games & puzzles | Audio-Visual | Predict the final upper faces |
| [`game-dice-cup-004`](tasks/game-dice-cup-004/instruction.md) | Games & puzzles | Audio-Visual | Predict the final upper faces by die type |
| [`game-marble-collision-001`](tasks/game-marble-collision-001/instruction.md) | Games & puzzles | Silent Video | Early-truncated 10-body marble arena collision surviving count prediction |
| [`ind-pulley-phase-001`](tasks/ind-pulley-phase-001/instruction.md) | Industry | Audio-Visual | Audio-visual rotary fault diagnostics to infer rotation direction, clicks-per-revolution harmonic order, lug trigger phase mod 72 deg, and instantaneous RPM across 5 strokes |
| [`sport-cueball-leave-001`](tasks/sport-cueball-leave-001/instruction.md) | Sports | Silent Video | High-speed continuous cue-ball spin positioning and final resting (x, y) prediction from mid-approach truncated pro snooker shots |
| [`sport-snooker-multicushion-001`](tasks/sport-snooker-multicushion-001/instruction.md) | Sports | Silent Video | Early-truncated real-match snooker shot outcome prediction (6 pockets + miss) |
| [`sport-tennis-serve-001`](tasks/sport-tennis-serve-001/instruction.md) | Sports | Audio-Visual | Early-truncated Full-HD (1920x980) real indoor tennis serve video + 48kHz native court audio predicting Hawk-Eye far-court bounce coordinates before ball landing |
| [`trans-f1-speed-001`](tasks/trans-f1-speed-001/instruction.md) | Transport & aerospace | Silent Video | First-person race car visual odometry instantaneous speed estimation |
| [`trans-fpv-heading-001`](tasks/trans-fpv-heading-001/instruction.md) | Transport & aerospace | Silent Video | First-person fixed-wing FPV 3D visual odometry cumulative heading integration |
| [`trans-rail-speed-001`](tasks/trans-rail-speed-001/instruction.md) | Transport & aerospace | Silent Video | Estimate five trackside radar speed readings from passing trains with known gauge and two reference passes |
| [`trans-rally-speed-001`](tasks/trans-rally-speed-001/instruction.md) | Transport & aerospace | Silent Video | Monocular instantaneous vehicle speed on two unpaved rally stages |
| [`trans-rally-speed-002`](tasks/trans-rally-speed-002/instruction.md) | Transport & aerospace | Silent Video | Monocular instantaneous vehicle speed on a continuous mountain rally stage |

</details>

<details>
<summary><strong>III-A · Cross-Modal Action Inverse Decoding</strong> (26 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`art-av-tapdance-sync-001`](tasks/art-av-tapdance-sync-001/instruction.md) | Arts & media | Audio-Visual | Match 5 silent real-camera videos from the same visual category to their 5 shuffled native 44.1 kHz audio recordings via temporal event synchronization. |
| [`comm-airwrite-kanji-001`](tasks/comm-airwrite-kanji-001/instruction.md) | Language & HCI | Silent Video | Recover five handwritten Han characters from finger motion in the air |
| [`comm-cw-keyer-001`](tasks/comm-cw-keyer-001/instruction.md) | Language & HCI | Silent Video | Silent International Morse Code (CW) message decoding from macro dual-lever iambic paddle finger and contact-arm micro-motion (~19.2 WPM) |
| [`comm-lipread-address-en-001`](tasks/comm-lipread-address-en-001/instruction.md) | Language & HCI | Silent Video | Silent continuous English lip reading from a public address |
| [`comm-lipread-address-fr-001`](tasks/comm-lipread-address-fr-001/instruction.md) | Language & HCI | Silent Video | Silent continuous French lip reading from a public address |
| [`comm-lipread-debate-001`](tasks/comm-lipread-debate-001/instruction.md) | Language & HCI | Silent Video | Silent fast-paced Mandarin Chinese lip reading from public debate |
| [`comm-lipread-jp-001`](tasks/comm-lipread-jp-001/instruction.md) | Language & HCI | Silent Video | Silent natural-speed Japanese lip reading from public TV drama |
| [`comm-lipread-news-001`](tasks/comm-lipread-news-001/instruction.md) | Language & HCI | Silent Video | Silent Mandarin Chinese lip reading from public broadcast |
| [`comm-lipread-ted-en-001`](tasks/comm-lipread-ted-en-001/instruction.md) | Language & HCI | Silent Video | Silent natural-speed English lip reading from public TED talk |
| [`comm-lipread-vertical-zh-001`](tasks/comm-lipread-vertical-zh-001/instruction.md) | Language & HCI | Silent Video | Silent natural-speed Mandarin lip reading from vertical news video |
| [`comm-morse-paddle-001`](tasks/comm-morse-paddle-001/instruction.md) | Language & HCI | Silent Video | Silent visual decoding of 12 International Morse Code characters keyed via Iambic Mode B dual-paddle squeeze keying from fixed 30fps hand close-ups |
| [`comm-phone-back-001`](tasks/comm-phone-back-001/instruction.md) | Language & HCI | Silent Video | Recover the phone entry |
| [`comm-phone-back-002`](tasks/comm-phone-back-002/instruction.md) | Language & HCI | Silent Video | Recover the phone entry |
| [`comm-qwerty-blind-001`](tasks/comm-qwerty-blind-001/instruction.md) | Language & HCI | Silent Video | High-speed silent blind QWERTY mechanical keyboard typing decoding |
| [`comm-signlang-news-001`](tasks/comm-signlang-news-001/instruction.md) | Language & HCI | Silent Video | Continuous Chinese Sign Language (CSL) translation from public TV broadcast |
| [`forensics-keystroke-acoustic-001`](tasks/forensics-keystroke-acoustic-001/instruction.md) | Forensics | Audio-Visual | Recover 15 random English words typed on an occluded mechanical keyboard using a 14-word acoustic calibration segment, 48 kHz keystroke audio, and lower wrist-edge cues. |
| [`game-hitbox-combo-001`](tasks/game-hitbox-combo-001/instruction.md) | Games & puzzles | Silent Video | Match 8 silent 60fps overhead HitBox all-button fighting-game handcam clips (zero LEDs, uniform 3.60s duration) to 12 candidate combo-trial recipes (8 matches + 4 distractors) |
| [`music-erhu-silent-001`](tasks/music-erhu-silent-001/instruction.md) | Music & acoustics | Silent Video | Silent fretless erhu visual-to-note transcription |
| [`music-guitar-tab-001`](tasks/music-guitar-tab-001/instruction.md) | Music & acoustics | Silent Video | Silent guitar tablature across string changes and position shifts |
| [`music-guitar-tab-002`](tasks/music-guitar-tab-002/instruction.md) | Music & acoustics | Silent Video | Silent classical guitar tablature with independent bass and melody |
| [`music-pen-click-song-001`](tasks/music-pen-click-song-001/instruction.md) | Music & acoustics | Silent Video | Identify a tune from silent pen-button presses |
| [`music-penbeat-silent-001`](tasks/music-penbeat-silent-001/instruction.md) | Music & acoustics | Silent Video | Transcribe two-pen percussion from silent video |
| [`music-piano-silent-001`](tasks/music-piano-silent-001/instruction.md) | Music & acoustics | Silent Video | Silent acoustic piano visual-to-note transcription |
| [`music-piano-silent-002`](tasks/music-piano-silent-002/instruction.md) | Music & acoustics | Silent Video | Silent two-hand grand piano transcription from an oblique angle |
| [`music-piano-silent-003`](tasks/music-piano-silent-003/instruction.md) | Music & acoustics | Silent Video | Silent two-hand piano transcription across a change in accompaniment |
| [`music-polyphonic-av-001`](tasks/music-polyphonic-av-001/instruction.md) | Music & acoustics | Audio-Visual | Multi-instrument polyphonic audio-visual disentanglement and target-player chromatic pitch/rest binding across 10 string-quartet excerpts (48 kHz native mono mix, strict zero-face 2x2 grid) |

</details>

<details>
<summary><strong>III-B · Geometric & Physical Inverse Decoding</strong> (38 tasks)</summary>

| Task ID | Domain | Modality | Task Description |
| :--- | :--- | :---: | :--- |
| [`art-camera-revisit-001`](tasks/art-camera-revisit-001/instruction.md) | Arts & media | Silent Video | Check which inspection positions a handheld camera revisited on a second pass |
| [`art-origami-crease-001`](tasks/art-origami-crease-001/instruction.md) | Arts & media | Multi-Image | Complexity-matched & symmetry-matched single-sheet origami crease pattern to 3D folded sculpture bijective inverse decoding |
| [`art-papercut-count-001`](tasks/art-papercut-count-001/instruction.md) | Arts & media | Silent Video | Predict the number of detached products after two rounds of folding and cutting |
| [`art-papercut-pattern-001`](tasks/art-papercut-pattern-001/instruction.md) | Arts & media | Silent Video | Reconstruct the repeated motif from folded cuts and a punch |
| [`art-papercut-pattern-002`](tasks/art-papercut-pattern-002/instruction.md) | Arts & media | Silent Video | Reconstruct the center, border and connections of a folded cutout |
| [`bio-av-horse-gait-sync-001`](tasks/bio-av-horse-gait-sync-001/instruction.md) | Biology | Audio-Visual | Match 5 silent outdoor equine gait videos to their 5 shuffled native 44.1 kHz hoofbeat audio recordings via cross-modal temporal rhythm synchronization. |
| [`bio-watermelon-ripeness-001`](tasks/bio-watermelon-ripeness-001/instruction.md) | Biology | Audio-Visual | Audio-visual ripeness classification of 6 field watermelons from synchronized hand-tap kinematics and acoustic cavity resonance |
| [`comm-paper-impressions-001`](tasks/comm-paper-impressions-001/instruction.md) | Language & HCI | Silent Video | Recover the line layout and selected handwriting from impressions on underlying sheets of ruled paper |
| [`comm-penbarrel-audio-001`](tasks/comm-penbarrel-audio-001/instruction.md) | Language & HCI | Audio-Visual | Recover the handwriting |
| [`comm-penbarrel-audio-002`](tasks/comm-penbarrel-audio-002/instruction.md) | Language & HCI | Audio-Visual | Recover the handwriting |
| [`comm-pentail-write-001`](tasks/comm-pentail-write-001/instruction.md) | Language & HCI | Silent Video | Hidden cursive English handwriting recovery solely from lower pen-barrel and hand kinematics |
| [`forensics-coin-ping-001`](tasks/forensics-coin-ping-001/instruction.md) | Forensics | Audio-Visual | Physical precious-metal coin acoustic ping authentication distinguishing 4 genuine silver coins from 4 counterfeit base-metal replicas |
| [`game-jigsaw-reconstruct-001`](tasks/game-jigsaw-reconstruct-001/instruction.md) | Games & puzzles | Silent Video | Recover the final cells and quarter-turns of selected loose physical jigsaw pieces. |
| [`geo-blast-distance-001`](tasks/geo-blast-distance-001/instruction.md) | Earth & architecture | Audio-Visual | Acoustic-visual propagation ranging (in meters) across 6 real-time distant quarry blast, demolition, and volcanic eruption field recordings |
| [`geo-floorplan-tour-001`](tasks/geo-floorplan-tour-001/instruction.md) | Earth & architecture | Silent Video | Cross-modal 1-to-1 matching between 8 silent first-person indoor building walkthrough videos and 12 randomly rotated unlabeled architectural floor plans (including 4 near-isomorphic distractors) |
| [`geo-hydraulic-jump-001`](tasks/geo-hydraulic-jump-001/instruction.md) | Earth & architecture | Silent Video | Order 7 laboratory open-channel hydraulic jumps by inflow Froude number (Fr1 = 2.71-10.0) and invert conjugate depth ratios via Belanger's equation. |
| [`geo-multicam-layout-001`](tasks/geo-multicam-layout-001/instruction.md) | Earth & architecture | Multi-Image | Bijective spatial matching between 6 uncalibrated wide-baseline indoor DSLR photographs and 6 labeled camera station pins/orientations on a laser-scanned architectural floor plan |
| [`geo-shaketable-drift-001`](tasks/geo-shaketable-drift-001/instruction.md) | Earth & architecture | Silent Video | Ordering 7 shuffled SDOF shake-table runs by excitation frequency, estimating each run's Hz, and identifying the resonance run of each model building |
| [`geo-tile-hollow-001`](tasks/geo-tile-hollow-001/instruction.md) | Earth & architecture | Audio-Visual | Tool-conditioned audio-visual classification of 10 ceramic floor/patio tile tapping clips as solid bonded vs hollow debonded |
| [`ind-av-lathe-sync-001`](tasks/ind-av-lathe-sync-001/instruction.md) | Industry | Audio-Visual | Match 6 silent real-camera industrial lathe/machining workshop videos to their 6 shuffled native 44.1 kHz audio recordings via temporal spindle and tool-contact synchronization. |
| [`ind-composite-tap-001`](tasks/ind-composite-tap-001/instruction.md) | Industry | Audio-Visual | Spatial-acoustic NDT coin-tap inspection of an aircraft composite wing to classify 8 unmarked surface coordinates as solid bonded vs hollow/delaminated |
| [`music-ripple-song-001`](tasks/music-ripple-song-001/instruction.md) | Music & acoustics | Silent Video | Identify a song and its excerpt from silent water ripples |
| [`music-ripple-song-002`](tasks/music-ripple-song-002/instruction.md) | Music & acoustics | Silent Video | Identify a song and its excerpt from silent water ripples |
| [`phys-balloon-count-001`](tasks/phys-balloon-count-001/instruction.md) | Physical sciences | Audio-Visual | Count the objects |
| [`phys-balloon-count-002`](tasks/phys-balloon-count-002/instruction.md) | Physical sciences | Audio-Visual | Count the objects |
| [`phys-balloon-count-003`](tasks/phys-balloon-count-003/instruction.md) | Physical sciences | Audio-Visual | Account for the balls |
| [`phys-chladni-video-001`](tasks/phys-chladni-video-001/instruction.md) | Physical sciences | Silent Video | Ordering 8 Full-HD live vibrating copper-plate Chladni standing-wave video clips by strictly ascending resonant excitation frequency (534 Hz to 4828 Hz) |
| [`phys-fluid-flow-001`](tasks/phys-fluid-flow-001/instruction.md) | Physical sciences | Silent Video | Non-monotonic heater wall-temperature inversion across 6 textbook pool-boiling phase-transition regimes (nucleate -> CHF -> transition -> Leidenfrost film boiling) |
| [`phys-focus-distance-001`](tasks/phys-focus-distance-001/instruction.md) | Physical sciences | Silent Video | Estimate three horizontal distances |
| [`phys-hidden-prop-av-001`](tasks/phys-hidden-prop-av-001/instruction.md) | Physical sciences | Audio-Visual | Joint audio-visual hidden liquid fill-fraction inversion across 7 mid-pour clips into 3 opaque vessels of differing heights and cavity geometries (48 kHz native acoustics) |
| [`phys-honeycomb-pressure-001`](tasks/phys-honeycomb-pressure-001/instruction.md) | Physical sciences | Multi-Image | Recover paired pressure measurements from a buckled elastomeric honeycomb |
| [`phys-photoelastic-stress-001`](tasks/phys-photoelastic-stress-001/instruction.md) | Physical sciences | Silent Video | Ordering 8 shuffled crossed-polarizer photoelastic macro samples of a V-notched beam by strictly ascending applied bending load |
| [`phys-pour-volume-001`](tasks/phys-pour-volume-001/instruction.md) | Physical sciences | Silent Video | Silent visual liquid flow-rate integration and hidden poured water mass estimation |
| [`phys-pour-volume-002`](tasks/phys-pour-volume-002/instruction.md) | Physical sciences | Silent Video | Estimate the volume of water poured into a cup from a silent video |
| [`phys-windtunnel-wake-001`](tasks/phys-windtunnel-wake-001/instruction.md) | Physical sciences | Silent Video | Inverting hidden upstream airfoil aerodynamic configuration and stall state from occluded wind-tunnel downstream smoke wakes |
| [`sport-badminton-tension-001`](tasks/sport-badminton-tension-001/instruction.md) | Sports | Audio-Visual | Ordering 7 live indoor badminton smash audiovisual clips by strictly ascending racket string tension (11 lbs to 31 lbs) |
| [`trans-rover-slip-001`](tasks/trans-rover-slip-001/instruction.md) | Transport & aerospace | Silent Video | Match rover wheel motion to instrumented slip records |
| [`trans-uav-gravity-accel-001`](tasks/trans-uav-gravity-accel-001/instruction.md) | Transport & aerospace | Silent Video | Monocular uncalibrated UAV gravity-anchored 3D metric horizontal acceleration inversion across 10 indoor flight clips (EuRoC MAV Vicon + IMU ground truth) |

</details>

## Data Provenance & License Notice

- **Code & Benchmark Harness:** Evaluation scripts, task manifests, and documentation are released under the [MIT License](LICENSE).
- **Research Use Only:** This benchmark (`v0.1`) is provided strictly for non-commercial academic research and model evaluation. Commercial redistribution or training-set ingestion is prohibited.
- **Media Provenance & Copyright:** Each task's `task.toml` records its `source_platform`, `source_id`, and `source_license`. Original captures and synthetic optics tasks use `CC-BY-4.0`; open academic dataset derivatives (Zenodo, HuggingFace, ETH3D, TUM RGB-D, NIST, etc.) remain governed by their original licenses; public video clips (YouTube, Bilibili) remain the copyright of their respective creators and are referenced solely for academic evaluation. Rights holders may [open an issue](https://github.com/vision-last-exam/vision-last-exam/issues/new) for prompt review and takedown.

## Citation

If you use Vision's Last Exam (VLE) in your research, please cite:

```bibtex
@misc{vle2026,
  title        = {Vision's Last Exam (VLE): A Native Multimodal Benchmark for Superhuman Visual Intelligence},
  author       = {Vision's Last Exam (VLE) Contributors},
  year         = {2026},
  version      = {v0.1.0},
  howpublished = {\url{https://github.com/vision-last-exam/vision-last-exam}}
}
```

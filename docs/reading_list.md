# Reading list: dataset construction stage

What to read before building the dataset tool and the NOAA caption dataset (30 Nov 2026). Every
entry was checked on NASA ADS / SciX; the bibcode is the citation key. Read in the order of the
sections. "Read for" says what to take from each paper for *this* stage, not a summary of it.

`Bibliography/` holds the BibTeX for every entry (`references.bib`) and a script that downloads the
open-access PDFs into `Bibliography/pdfs/` (not tracked): `python Bibliography/fetch_papers.py`.
The "Folder" column is where the owner's personal library keeps a copy. Entries marked *paywalled*
need university access.

## 1. Closest prior work: is our dataset new? (read first)

| Paper | Bibcode | Folder | Read for |
|---|---|---|---|
| Shao et al. 2026, *JW-VL: A Vision-language Model for Solar Physics*, RAA | `2026RAA....26i5007S` (arXiv:2603.28504) | `Applications/Solar` | The closest work. Sec. 2: NOAA SRS/event reports + SolarMonitor turned into descriptions, Q&A and OCR by a teacher model (QVQ-Max), ~60k annotations on ~10k images, expert accept/reject. Note what they do **not** report: measured precision, dataset release, licence. This decides our novelty claim. |
| Baek et al. 2024, *Deep learning-based solar image captioning*, AdSpR | `2024AdSpR..73.3270B` | `Datasets` (*paywalled*, already in library) | The only open solar caption dataset found (DeepSDO description, KASI). Text from NASA SDO gallery scripts, full-disk images, 9 event types. A local profile of the copy in `context/Datasets/DeepSDO/`: 1049 image-caption pairs but only 226 unique captions (the same caption repeats over consecutive days), median 75 characters, a few malformed lines, no licence file in the archive. |
| Zaman et al. 2025, *AstroLLaVA*, SCI-FM@ICLR | `2025arXiv250408583Z` | `Applications/Solar` (already in library) | ~30k astronomy images with captions and Q&A from APOD, ESO and Hubble; model, code and training set released. A template for what an open release looks like. |
| Wang et al. 2026, *JW-SSD: sunspot classification benchmark* | `2026arXiv260819192W` | `Datasets` | 36,553 HMI SHARP magnetogram-continuum pairs, Mount Wilson classes, open. Labels, not text: a candidate input for NOAA-style captions, and a leakage risk (same active regions as ours). |
| Shao et al. 2026, *JW-FD_V2: 15-year flare forecasting dataset* | `2026arXiv260819195M` | `Datasets` | HMI crops + NOAA SRS + flare lists, split by active region to avoid temporal leakage. Read the split section: the same leakage problem applies to us. |

## 2. Recipes: from structured labels to rich text

The venue column says where each paper was peer-reviewed. "Preprint" means no venue could be
confirmed from SciX or the arXiv record (checked 30 Nov 2026); cite those as arXiv preprints.

The 2024–2025 papers update the 2023 recipe in three ways that matter here: the LLM writing the text
is given **explicit facts from expert tools** instead of guessing from the image (DenseFusion,
Image Textualization: our tools are the archive match, HEK and the NOAA catalog), **data is
collected without distilling proprietary models** (Molmo/PixMo: our open-source constraint), and
**the mix of data sources is tuned** (Cambrian-1: our open-dataset mixing).

| Paper | Venue | Bibcode | Folder | Read for |
|---|---|---|---|---|
| Deitke et al., *Molmo and PixMo* | CVPR 2025 | `2025cvpr.conf...91D` (arXiv:2409.17146) | `Origins` | **Read first in this section.** Detailed captions, Q&A and pointing data collected from people, without external VLMs, and an open model built on them that competes with proprietary ones. The current reference for "open data, no distillation", which is our positioning, and for how human-written detail is collected efficiently. |
| Li et al., *DenseFusion-1M* | NeurIPS 2024 | `2024arXiv240708303L` | `Origins` | Outputs of perception experts (detection, OCR, tagging...) are given to an MLLM as explicit priors, and it writes dense descriptions from them. The modern form of "verified facts → rich text". |
| Pi et al., *Image Textualization* | Preprint | `2024arXiv240607502P` | `Origins` | MLLM + vision experts in a loop to produce detailed descriptions **and check them for hallucinations**, plus benchmarks for detailed-description quality. The closest recipe to checking each generated text against its facts. |
| Tong et al., *Cambrian-1* | NeurIPS 2024 | `2024arXiv240616860T` | `Origins` | The data-curation section: balancing data sources and their ratios. The reference for the open-dataset mixing decision. |
| Muhtar et al., *LHRS-Bot* | Preprint | `2024arXiv240202544M` | `Applications/Remote Sensing` | Remote-sensing captions built from volunteered geographic information (OpenStreetMap features) attached to each image. A catalog → caption analogue, like NOAA/HEK → caption. |
| Kuckreja et al., *GeoChat* | CVPR 2024 | `2024cvpr.conf.2629K` (arXiv:2311.15826) | `Applications/Remote Sensing` (already in library) | Sec. 4: detection/classification labels → attributes → short descriptions → Vicuna-v1.5 7B writes conversations from text alone; ~318k samples; no check of the generated text reported. The gap we fill. |
| Liu et al., *Visual Instruction Tuning* (LLaVA) | NeurIPS 2023 (oral) | `2023arXiv230408485L` | `Origins` (already in library) | The founding recipe: a text-only LLM turns captions + boxes into conversations. Read Sec. 3 for the idea; the later papers above replace its details. |
| Liu et al., *Improved Baselines with Visual Instruction Tuning* (LLaVA-1.5) | CVPR 2024 | `2024cvpr.conf.2484L` (arXiv:2310.03744) | `Origins` | MLP projector + response-format prompts; how short-answer and free-form data are mixed. |
| Li et al., *LLaVA-Med* | Preprint (venue not confirmed) | `2023arXiv230600890L` | `Applications/Biomedical` | Figure-caption pairs from PubMed Central papers → LLM-generated instructions. The closest analogue to our **paper** dataset. |
| Chen et al., *ShareGPT4V* | Preprint (venue not confirmed) | `2023arXiv231112793C` | `Origins` | Detailed captions from a strong proprietary model, scaled by a caption model. Skim: Molmo/PixMo is the open alternative. |

## 3. Captions from scientific papers

| Paper | Bibcode | Folder | Read for |
|---|---|---|---|
| Hsu et al. 2021, *SciCap* | `2021arXiv211011624H` | `Datasets` | Figure-type classification, sub-figure (panel) identification and caption cleaning at scale. Directly relevant to our figure extraction and multi-panel problem. |
| Li et al. 2024, *Multimodal ArXiv* (ArXivCap / ArXivQA) | `2024arXiv240300231L` | `Datasets` | 6.4M figures / 3.9M captions from 572k arXiv papers, and Q&A generated from the figures by a strong VLM. How caption data from papers is cleaned and used at scale. |
| Mishra-Sharma et al. 2024, *PAPERCLIP* | `2024arXiv240308851M` | `Applications/Astronomy` | Links Hubble observations to the text of their observing proposals, with LLM-guided summarization. The same idea as ours (archive observation ↔ scientific text), in another field. |

## 4. Evaluation and verification of generated text

| Paper | Bibcode | Folder | Read for |
|---|---|---|---|
| Ren et al. 2026, *AstroVLBench* | `2026arXiv260424589R` | `Applications/Astronomy` | 4,100 expert-verified instances; how they verified them. Model for our benchmark. |
| Shi et al. 2025, *AstroMMBench* | `2025arXiv251000063S` | `Applications/Astronomy` | Benchmark design for astronomy figures. |
| Koblischke et al. 2026, *Semantic Search for 100M+ Galaxy Images Using AI-generated Captions*, ApJ | `2026ApJ..1005..170K` | `Applications/Astronomy` | VLM-generated captions used as training signal at scale, and how they judged whether the captions were good enough. |
| Wilson 1927, *Probable Inference, the Law of Succession, and Statistical Inference*, JASA | `1927JASA...22..209W` | — (*paywalled*) | The score interval we use for precision. Short; read the derivation. |
| Agresti & Coull 1998, *Approximate is Better than "Exact" for Interval Estimation of Binomial Proportions*, Am. Stat. | `1998AmSta..52..119A` | — (*paywalled*) | Why Wilson beats Wald and "exact" intervals at small n. Citation for the choice. |

## 5. Domain sources for rigorous NOAA captions

| Paper | Bibcode | Folder | Read for |
|---|---|---|---|
| McIntosh 1990, *The Classification of Sunspot Groups*, SoPh | `1990SoPh..125..251M` | `Applications/Solar` | The primary definition of the McIntosh classes our caption templates translate. The prototype templates cite the SIDC web page; the paper is the source to cite. |
| Hurlburt et al. 2012, *Heliophysics Event Knowledgebase for SDO and Beyond*, SoPh | `2012SoPh..275...67H` | `Applications/Solar` | What HEK events are, who reports them and how reliable each module is. Needed before HEK becomes a verification source. |
| Roy et al. 2025, *Surya: Foundation Model for Heliophysics* | `2025arXiv250814112R` | `Applications/Solar` (already in library) | Re-read the data section: which SDO channels and preprocessing Surya expects, so that re-queried crops match its input. |

## 6. The second model family (triage)

| Paper | Bibcode | Folder | Read for |
|---|---|---|---|
| Chen et al. 2024, *InternVL 2.5* | `2024arXiv241205271C` | `Origins` | The candidate non-Qwen model for triage: model sizes and hallucination results (check the licence on each model card). |
| Bai et al. 2025, *Qwen2.5-VL Technical Report* | `2025arXiv250213923B` | `Origins` | The first-choice vision model; read the grounding and document-parsing sections (figure and axis reading). |

## Cite, do not read now

Pesnell et al. 2012 (`2012SoPh..275....3P`, SDO), Lemen et al. 2012 (`2012SoPh..275...17L`, AIA),
Schou et al. 2012 (`2012SoPh..275..207S`, HMI): the standard instrument citations for any paper
that uses the data.

# Decision log

One entry per decision, with its reason. When a rule stops being true, edit it instead of adding a
contradicting one. The starting set is in `CONTEXT.md` section 3.

## 2026-11-18

- **Early small VLM prototype.** Build it in `vlm/` as soon as a few verified samples exist and
  keep iterating while more data is verified. *Why:* fast feedback on whether the data helps the
  model, instead of verifying thousands of samples blind.
- **Skeleton scope.** Folders, per-folder CI, minimal shared `pyproject.toml` (ruff + pytest) and
  `contracts/` placeholders. No `src/` package layout until the prototype is validated. *Why:* the
  project is still exploratory; packaging waits for validation.
- **`vlm/` starts empty.** *Why:* priority is better data; the prototype is ported when the first
  small batch exists.

## 2026-11-22

- **Tests are designed together, before the code.** For every new function or class we agree the
  test cases first, then implement. Every code folder has a `tests/` directory from day one. Also
  added to the `/ml-development` skill (rule 11, `references/testing.md`). *Why:* so what we build
  does what the owner wants, and the owner states the intended behaviour explicitly.

## 2026-11-30

- **Precision and variety over volume.** The paper dataset is worth having for phenomena the NOAA
  catalog cannot describe (eruptions, prominences, jets, waves), not for its size. The tool drops
  doubtful samples rather than keeping them. *Why:* NOAA-based captions already give cheap volume.
- **The tool is built for automation, not for hand labelling 500 papers.** Human time goes to three
  jobs: a small, fully annotated gold set (recall and per-stage diagnosis), a yes/no audit of a
  random sample of accepted output (precision), and review of the doubtful cases. *Why:* full
  annotation costs hours per paper; a yes/no check of a figure crop next to its SDO crop costs
  seconds.
- **Precision is reported with a Wilson score interval**, never the normal (Wald) approximation.
  *Why:* near 95% precision and with tens of samples the Wald interval is too narrow and can pass
  1.0; Wilson stays inside [0, 1] and has correct coverage.
- **Measure the yield before building more.** Count, on about 20 random papers from the DB, how many
  survive each step: papers → figures → SDO figures → panels → panels with recoverable instrument,
  channel, time and region. *Why:* the old pipeline produced metadata for only 2 papers, so the
  ceiling of the paper dataset is unknown, and it decides whether automation or more journals is
  the better investment.
- **A label field is accepted only when independent sources agree**; disagreement sends the sample
  to review or drops it. Matching against the SDO archive is the main check for instrument, channel,
  time and region. A second, different open-source model family (not Qwen) is used only to sort
  which samples need human review, never to accept a sample on its own. *Why:* a model checking its
  own output repeats its own errors.
- **Text claims are checked by the owner.** The archive can confirm where and when, but not what the
  paper says the image shows. The owner marks text claims by hand in a review file.
- **The phenomenon distribution of accepted samples is tracked**, not only their count. *Why:*
  matching works best on plain images, so the accepted set can drift toward active regions.
- **Captions: verifiable facts first, richer text second.** Version 1 turns checked facts into text;
  version 2 tests richer descriptions an LLM writes from those facts (LLaVA and GeoChat, updated by
  DenseFusion-1M and Image Textualization), each checked against the facts it was built from.
- **A NOAA-catalog caption dataset is built in parallel**, with the same rigour (audited templates,
  verified catalog fields), and compared with the paper dataset.
- **Matching follows Julio Flórez's approach.** His branch `iss3` of `sdo-paper-to-observation`
  (HEK event search and `cv2.matchTemplate`) is the basis for the redesigned matching stage, and he
  is credited by name wherever that stage is described. The `feature/lightglue` branch (the owner's
  idea of feature matching with DISK + LightGlue) has not worked yet and is not used for now.
- **A copilot version mixes open datasets with ours, balanced.** Open solar image-text or label
  datasets (so far: DeepSDO description, JW-SSD, JW-FD; licences not yet verified) are used together
  with our paper and NOAA datasets in one version of the model, with the mix balanced so no source
  dominates. Each source is also evaluated on its own. *Why:* more variety, and the comparison shows
  what each source adds. One split by time and active region applies across **all** sources, so an
  active region seen in training through an open dataset cannot reappear in our test set.
- **`Bibliography/` is tracked without PDFs.** It holds `papers.csv`, `references.bib` (SciX export)
  and `fetch_papers.py`, which downloads the open-access PDFs into the ignored `Bibliography/pdfs/`.
  *Why:* the repository is public; 11 of the arXiv papers only license arXiv to distribute them and
  the journal articles are under publisher copyright, so committing PDFs would redistribute them.

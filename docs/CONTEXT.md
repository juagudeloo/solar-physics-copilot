# solar-physics-copilot: context and decisions (handoff, 18 Nov 2026)

This file lets a new session design the repository without the earlier conversation. Written from
the main PhD session in `Doctorado/`. Details live in the repos named below; this file only orients.

## 1. The owner and how to work with them

- Juan Esteban Agudelo, PhD year 2, Universidad Nacional de Colombia. Advisor Santiago Vargas
  Domínguez; co-advisor Andrés Muñoz-Jaramillo (SwRI, project scientist for Surya).
- Has limited weekly time for the PhD, so he cannot afford slow iteration.
- He is **learning while building**: he must be able to read, explain and defend every line and
  every number. Chat in Spanish; code, docstrings, docs and notebook markdown in English.
- Follow the `/ml-development` skill (`~/.claude/skills/ml-development/`): propose conceptual
  design before building and wait for his OK, offer him the keyboard first for code with
  conceptual content, Google docstrings with `Examples:`, numbered block comments, Pydantic
  `BaseModel` for data, baseline first, decision log, never work on `main`.
- That skill contains only general practices. Never import his employer's company-specific rules.
- Open-source models only in the runtime stack (Qwen3-8B text; Qwen2-VL/2.5-VL vision).
- References must come from NASA ADS or SciX, never written from memory; otherwise flag as
  unverified.
- Papers restricted to 2024 or earlier (co-advisor directive).

## 2. What exists today (three repos plus one side project)

| Repo (under `Doctorado/`) | What it is |
|---|---|
| `sdo-paper-to-observation/` | 4-stage CLI: find papers (ADS/SciX, 503 A&A papers 2010-2024 in a SQLite DB), extract solar figures, LLM metadata (Qwen3-8B), re-query the SDO/VSO submap. HEK event location and OpenCV template matching were Julio Flórez's part and are **not** in this repo. Has its own `CLAUDE.md`. |
| `vision-language-model-surya/` | Prototype VLM: frozen Surya encoder, crop tokens of the region and pool to 256, trainable MLP projector (1280 to 4096, ~22M params), frozen Qwen3-8B (bf16, gradient checkpointing). Captions come from fixed templates over the NOAA catalog. |
| `suvi-sdo-generalization/` | Side project with an external SUVI collaborator. Lower priority. **Stays a separate repo.** |

Prototype results (run 2, 139 train samples from 18 days, evaluated on 4 held-out days, n=19):
hemisphere 17/19 vs 7/19 baseline; latitude error 8.1 vs 14.2 degrees; longitude error 31.3 vs
38.4 degrees. The model learns "where", not "what". Small sample: say n next to every figure.

Known pipeline problems: Qwen3-8B mislabels figures whose caption has more panels than saved images
(Song Fig. 5); Qwen2.5-14B mislabels Song Fig. 2; the JSONs in `output/metadata/` are not ground
truth; the pipeline's `sdo_query.py` fails to import with sunpy >= 7 (fixed on the CI branch with
`from __future__ import annotations`; also broken on `main`).

## 3. Decisions taken (18 Nov 2026)

1. **New repo `solar-physics-copilot`**, a monorepo with folders `pipeline/`, `vlm/`, `agent/`,
   `contracts/` (versioned JSON schemas), `docs/`. One CI workflow with a job per folder and path
   filters. Redesigned **from scratch**, including what comes from `sdo-paper-to-observation`.
2. **Identity:** the data pipeline is a central part of the repo, not just infrastructure.
3. **The old repos stay untouched** until the new repo replicates what they do. Only then are they
   archived or deleted. `sdo-paper-to-observation` stays as-is so Julio can keep experimenting on
   the cluster; no cut to coordinate with him.
4. **Dataset home: HuggingFace.** Condition: every paper used must be cited, otherwise it is
   plagiarism. Also (copyright, not yet verified): citing is not enough to redistribute the
   original figures. Safest is to publish references (bibcode/DOI), metadata and the crops
   re-queried from SDO, not the extracted figures; check each paper's licence. `contracts/` should
   require bibcode, DOI and licence per sample.
5. **Two datasets, compared:** (a) papers to observations (the pipeline), (b) captions generated
   from NOAA labels. Juan believes (b) does not exist published and that GeoChat uses that
   strategy; **both claims are unverified** and need ADS/arXiv references before any paper or
   poster states them. A shared sample schema with a `source` field (`paper` | `noaa`) is proposed.
6. **Priority is now better data**, not rebuilding the VLM. The earlier plan (rebuild the VLM from
   scratch with the `ml-development` workflow as the first Notion task) is postponed; he already
   knows how to build the prototype. The ~20 images from Julio are not the starting point.
7. **Order of work:** skeleton first (`vlm/`, `contracts/`, reused CI; mechanical), then review of
   the pipeline stage by stage, deciding together what to keep or redesign before writing any
   redesign code.
8. **Absorb Julio's part** (HEK + template matching, steps 4-5) rather than depend on him. His
   authorship must be credited. His Notion tasks database is not shared with us.
9. **`agent/` uses only the pipeline's CLI plus a versioned schema**, no cross-folder imports
   (a past cross-repo split, `nasa_ads_sdo`, had to be merged back).
10. **CI:** three local branches `ci/github-actions` exist in the three old repos (62, 52 and 27
    tests green in clean venvs). They were **not pushed**. The pipeline and VLM ones are to be
    redone on the new structure; SUVI's no longer needs a separate decision. Their commits live in
    each repo's `.git`; the workflows and `docs/CI.md` are the source to reuse.
11. **Git:** `Doctorado/` is not a repo. This repo is at `Doctorado/solar-physics-copilot/`, empty,
    with one empty commit on `main` and work on `feature/repo-skeleton`. Never commit to `main`;
    merge via PR only.

## 4. Open questions for the design session

- Exact folder layout and the first schemas in `contracts/` (sample, provenance, validation
  report).
- Pipeline review per stage: keep, port module by module, or redesign (schema-first with Pydantic,
  deterministic validation inside the pipeline, multi-panel figure handling).
- Provenance and licence policy for the HuggingFace dataset (what may be redistributed).
- Verification of the NOAA-captions and GeoChat claims.
- Whether `vlm/` keeps the prototype code or starts empty until the data work lands.
- Notion roadmap re-base: a proposal exists in the main session but **nothing was written to
  Notion**; it must be adjusted to "data first" before applying. Planned `PHD` unique-ID prefix
  for Jira-like ticket names.
- Pending email to Julio asking for his matching notebooks/repo link (not drafted).

## 5. Authoritative sources

- `Doctorado/CLAUDE.md` (cross-cutting context, not versioned) and `Doctorado/context/`
  (`hito_arquitectura_VLM.md`, `agent_project_summary.md`).
- `sdo-paper-to-observation/CLAUDE.md` and `vision-language-model-surya/CLAUDE.md`,
  `docs/prototype_run_2026-10-09.md`.
- Notion "PhD Roadmap" for dates; the sprint structure in `hito_arquitectura_VLM.md` is the
  offline fallback.

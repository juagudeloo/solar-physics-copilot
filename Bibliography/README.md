# Bibliography

The references for this project, tracked in git **without the PDFs**.

| File | What it is |
|---|---|
| `papers.csv` | The list: bibcode, year, first author, title (all from SciX), short name, reading-list section, open-access PDF link (empty if paywalled). Edit this file to add or remove a paper. |
| `references.bib` | BibTeX for every paper in `papers.csv`, exported from NASA ADS / SciX. Citation keys are bibcodes. |
| `fetch_papers.py` | Downloads the open-access PDFs into `pdfs/`, named `<year> - <first author> - <title>.pdf`, and lists the paywalled ones. |
| `pdfs/` | Local copies. **Not tracked** (see `.gitignore`). |

The reading order and notes on each paper are kept outside this repository.

## Get the PDFs

```bash
python Bibliography/fetch_papers.py
```

Only the standard library is needed. Files that already exist are skipped (`--force` downloads them
again). Paywalled papers are printed at the end with their SciX link.

## Why the PDFs are not in git

This repository is public, so a committed PDF is a redistributed PDF. Most arXiv papers only grant
arXiv a non-exclusive licence to distribute them, and the journal articles here are under publisher
copyright. Keeping the list, the BibTeX and the script in git gives every clone the same shelf
without redistributing anything.

## Adding a paper

1. Find it on [SciX](https://scixplorer.org) and add a row to `papers.csv` (bibcode, year, first
   author as `Last, I.`, title, a short name, the reading-list section, and the arXiv PDF link if
   there is one).
2. Regenerate `references.bib` with the SciX export API (`POST /v1/export/bibtex` with the list of
   bibcodes); do not edit entries by hand.
3. Add it to the reading list with what to read it for.
4. Run `fetch_papers.py`.

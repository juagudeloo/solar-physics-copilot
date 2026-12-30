"""Download the open-access PDFs listed in ``papers.csv`` into ``Bibliography/pdfs/``.

The PDFs are not tracked by git: most papers only grant arXiv a licence to distribute them, so this
public repository keeps the list and this script, and each clone downloads its own copy. Papers
without a ``pdf_url`` are paywalled and are reported at the end, to be fetched with university
access. Uses only the standard library, so it runs with any Python 3.10+.

Usage:
    python Bibliography/fetch_papers.py            # download what is missing
    python Bibliography/fetch_papers.py --force    # download everything again
"""

import argparse
import csv
import re
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPERS_CSV = HERE / "papers.csv"
PDF_DIR = HERE / "pdfs"
USER_AGENT = "solar-physics-copilot-bibliography/0.1"
PAUSE_SECONDS = 3  # arXiv asks automated clients to pause between requests


def pdf_path(year: str, first_author: str, title: str) -> Path:
    """Build the local file name for one paper: ``<year> - <first author> - <title>.pdf``.

    Characters that Windows, macOS or Google Drive reject in file names are replaced, so the same
    folder can be copied anywhere: a colon becomes `` -``, a slash becomes ``-``, and ``"``,
    ``?``, ``*``, ``<``, ``>``, ``|`` and ``\\`` are dropped.

    Args:
        year: Publication year, e.g. ``"2026"``.
        first_author: First author as ``"Last, I."``, e.g. ``"Shao, M."``.
        title: Paper title as SciX gives it.

    Returns:
        Path inside ``PDF_DIR``.

    Examples:
        >>> pdf_path("2026", "Shao, M.", "JW-VL: A Vision-language Model for Solar Physics").name
        '2026 - Shao, M. - JW-VL - A Vision-language Model for Solar Physics.pdf'
        >>> pdf_path("1998", "Agresti, A.", 'Approximate is Better than "Exact"').name
        '1998 - Agresti, A. - Approximate is Better than Exact.pdf'
    """
    safe_title = re.sub(r"\s*:\s*", " - ", title).replace("/", "-")
    safe_title = re.sub(r'["?*<>|\\]', "", safe_title)
    safe_title = " ".join(safe_title.split())
    return PDF_DIR / f"{year} - {first_author} - {safe_title}.pdf"


def download_pdf(url: str) -> bytes:
    """Download one URL and check that the answer really is a PDF.

    Args:
        url: Direct link to the PDF.

    Returns:
        The raw PDF bytes.

    Raises:
        ValueError: If the server answered with something that is not a PDF (an HTML error or
            login page, for example).
    """
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    if not data.startswith(b"%PDF"):
        raise ValueError(f"not a PDF ({len(data)} bytes)")
    return data


def main() -> None:
    """Download every missing open-access PDF and list the paywalled ones."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="download files that already exist")
    args = parser.parse_args()

    # 1. Read the list of papers; it is the single source of truth for this folder.
    with PAPERS_CSV.open(newline="") as handle:
        papers = list(csv.DictReader(handle))
    PDF_DIR.mkdir(exist_ok=True)

    # 2. Download each open-access paper that is missing, writing only files that are real PDFs.
    paywalled = []
    for paper in papers:
        if not paper["pdf_url"]:
            paywalled.append(paper)
            continue
        target = pdf_path(paper["year"], paper["first_author"], paper["title"])
        if target.exists() and not args.force:
            print(f"exists  {target.name}")
            continue
        try:
            target.write_bytes(download_pdf(paper["pdf_url"]))
            print(f"ok      {target.name}")
        except Exception as exc:  # noqa: BLE001 - report and continue with the next paper
            print(f"FAILED  {paper['short_name']}: {exc}")
        time.sleep(PAUSE_SECONDS)

    # 3. Report what has to be fetched by hand.
    if paywalled:
        print("\nNo open-access copy (get these with university access):")
        for paper in paywalled:
            print(f"  {paper['short_name']:28s} https://scixplorer.org/abs/{paper['bibcode']}")


if __name__ == "__main__":
    main()

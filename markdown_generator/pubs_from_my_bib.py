#!/usr/bin/env python3
"""Generate _publications/*.md (and per-paper .bib files) from files/my_pub.bib.

Usage (from the repository root):
    pip install pybtex
    python markdown_generator/pubs_from_my_bib.py

Journal articles go under "Journal Articles", everything else under
"Conference Papers". To link a PDF, add the bib key and the file name
(inside files/paper/) to PDFS below. Re-running overwrites the pages it
generated earlier and removes pages for entries no longer in the bib.
"""
import html
import re
from pathlib import Path

from pybtex.database import BibliographyData, parse_file
from pybtex.richtext import Text

ROOT = Path(__file__).resolve().parent.parent
BIB = ROOT / "files" / "my_pub.bib"
OUT = ROOT / "_publications"
BIB_OUT = ROOT / "files" / "bib"
MY_LAST_NAME = "Galassi"
MARKER = "generated_from: my_pub.bib"

# bib key -> PDF file name in files/paper/
PDFS = {
    "caporali2024deformable": "Deformable_Linear_Objects_Manipulation_With_Online_Model_Parameters_Estimation.pdf",
    "10970007": "GNN_Topology_Representation_Learning_for_Deformable_Multi-Linear_Objects_Dual-Arm_Robotic_Manipulation.pdf",
    "10742556": "DLO_Perceiver_Grounding_Large_Language_Model_for_Deformable_Linear_Objects_Perception.pdf",
    "caporali2022fastdlo": "FASTDLO_Fast_Deformable_Linear_Objects_Instance_Segmentation.pdf",
    "caporali2023rt": "RT-DLO_Real-Time_Deformable_Linear_Objects_Instance_Segmentation.pdf",
    "caporali2023deformable": "Deformable_Linear_Objects_3D_Shape_Estimation_and_Tracking_From_Multiple_2D_Views.pdf",
    "meattini2025programming": "Programming_Robot_Interaction_Behavior_During_Kinesthetic_Teaching_Exploiting_sEMG-Based_Interfacing_and_Vibrotactile_Feedback.pdf",
    "galassi2021robotic": "robotic+wires+manipulation_+POST+PRINT.pdf",
    "caporali2021combining": "combining_postprint.pdf",
    "fresnillo2021deformable": "ICPS+conference+post+print.pdf",
    "caporali20213d": "shape3d_postprint.pdf",
    "10802495": "postprint.pdf",
    "10637081": "monocular.pdf",
    # TODO: add accepted manuscripts (not IEEE Xplore versions) for
    # "galassi2024attention" and "10896840" -- see TODO.md
}


def plain(latex: str) -> str:
    """LaTeX field -> plain unicode text ({\\v{Z}}agar -> Žagar, drops braces)."""
    return re.sub(r"\s+", " ", Text.from_latex(latex).render_as("text")).strip()


def esc(s: str) -> str:
    """Escape for a single-quoted YAML string holding HTML."""
    return html.escape(s, quote=True).replace("'", "''")


def author_name(person) -> str:
    first = " ".join(plain(n) for n in person.first_names + person.middle_names)
    initials = " ".join(p[0] + "." for p in re.split(r"[\s-]+", first) if p)
    last = " ".join(plain(n) for n in person.prelast_names + person.last_names)
    name = f"{initials} {last}".strip()
    return f"<b>{name}</b>" if MY_LAST_NAME in last else name


def main():
    bib = parse_file(str(BIB))
    BIB_OUT.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    written = set()

    for key, entry in bib.entries.items():
        f = entry.fields
        title = plain(f["title"])
        year = f["year"]
        is_journal = entry.type.lower() == "article"
        venue = plain(f.get("journal") or f.get("booktitle", ""))
        authors = ", ".join(author_name(p) for p in entry.persons.get("author", []))

        details = ""
        if f.get("volume"):
            details += f", vol. {f['volume']}"
            if f.get("number"):
                details += f", no. {f['number']}"
        if f.get("pages"):
            details += f", pp. {f['pages'].replace('--', '-')}"
        citation = f"{authors} ({year}). &quot;{html.escape(title)}.&quot; <i>{html.escape(venue)}</i>{details}."

        slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:80].rstrip("-")
        name = f"{year}-{slug}"

        # Per-paper BibTeX download (keywords dropped to keep it short)
        single = BibliographyData({key: entry})
        single.entries[key].fields.pop("keywords", None)
        (BIB_OUT / f"{key}.bib").write_text(single.to_string("bibtex"), encoding="utf-8")

        doi = f.get("doi", "").strip().rstrip(".,")
        lines = [
            "---",
            f"title: '{esc(title)}'",
            "collection: publications",
            f"category: {'manuscripts' if is_journal else 'conferences'}",
            f"permalink: /publication/{name}",
            f"date: {year}-01-01",
            f"venue: '{esc(venue)}'",
        ]
        if key in PDFS:
            assert (ROOT / "files" / "paper" / PDFS[key]).exists(), PDFS[key]
            lines.append(f"paperurl: '/files/paper/{PDFS[key]}'")
        lines += [
            f"bibtexurl: '/files/bib/{key}.bib'",
            # citation is already HTML; only single quotes need YAML-escaping
            "citation: '" + citation.replace("'", "''") + "'",
            MARKER,
            "---",
            "",
        ]
        if doi:
            lines.append(f"DOI: [{doi}](https://doi.org/{doi})")
        else:
            q = title.replace(" ", "+")
            lines.append(f"Find this paper on [Google Scholar](https://scholar.google.com/scholar?q={q}).")

        out = OUT / f"{name}.md"
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        written.add(out.name)
        print(f"{'J' if is_journal else 'C'} {year} {'PDF' if key in PDFS else '   '} {title[:70]}")

    # Remove pages generated earlier for entries no longer in the bib
    for old in OUT.glob("*.md"):
        if old.name not in written and MARKER in old.read_text(encoding="utf-8"):
            old.unlink()
            print(f"removed stale {old.name}")


if __name__ == "__main__":
    main()

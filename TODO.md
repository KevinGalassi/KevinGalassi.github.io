# Website TODO

Things still to fill in. This file is excluded from the published site (see `exclude` in `_config.yml`).

## Sidebar profile (`_config.yml`, `author:` section)

- [ ] `email`: currently empty (no email shown); fill in only if you want it public

## CV details to check (`_pages/cv.md`, `_pages/about.md`)

- [ ] Ph.D. dates: the CV says Nov. 2020 – Nov. 2025 (Ph.D. + postdoc) in one place and
      Nov. 2021 – Mar. 2025 in the commented-out Education section. Add the Ph.D. years to Education.
- [ ] Ph.D. thesis title: the CV's active entry uses the M.Sc. thesis title
      ("Motion and trajectory planning…"); the website uses
      "Robotic Learning for Perception and Manipulation of Deformable Objects" for the Ph.D.
- [ ] ROBOSECT: the CV says "Ex CEO & Co-Founder, 2023 – Ongoing"; the website shows
      "Co-Founder (former CEO), 2023 – present"
- [ ] Patent: add the title (only the number 102023000014613 is listed)
- [ ] Optional: upload a PDF of the CV to `files/` and link it from `_pages/cv.md`
- [ ] Template sample content is still in `_talks/`, `_portfolio/`
      (hidden from the menu, but the pages are still built); delete it or replace it with your own

## Missing PDFs

The IEEE Xplore (publisher) versions were removed because IEEE does not allow posting them on personal sites.
Add the accepted manuscript (author's version) to `files/paper/`, then add it to `PDFS` in
`markdown_generator/pubs_from_my_bib.py` and re-run the script.

- [ ] `galassi2024attention`: Attention-Based Cloth Manipulation from Model-free Topological Representation (ICRA 2024)
- [ ] `10896840`: Mechatronic Integration of a Dual-Arm Robotic System for Wiring Harness Manufacturing (T-MECH 2025)

No PDF was provided for these (optional):

- [ ] `meattini2022experimental`: Experimental evaluation of intuitive programming of robot interaction behaviour… (IFAC 2022)
- [ ] `galassi2022cable`: Cable detection and manipulation for DLO-in-hole assembly tasks (ICPS 2022)
- [ ] `pasquali2023fast`: A Fast Score-Based Method for Robotic Task-Free Point-to-Point Path Learning (AIM 2023)
- [ ] `10637054`: Scalable Shared Encoding Architecture for Learning-Based Error Detection… (AIM 2024)

## Missing DOIs (`files/my_pub.bib`)

Without a DOI the page links to a Google Scholar search instead.

- [ ] `meattini2022experimental` (IFAC-PapersOnLine 2022)
- [ ] `galassi2022cable` (ICPS 2022)
- [ ] `pasquali2023fast` (AIM 2023)

## Incomplete bib details (optional)

Missing volume/number/pages, so the citation line is shorter:

- [ ] `caporali2024deformable` (RA-L 2024)
- [ ] `caporali2023rt` (TII 2023)
- [ ] `caporali2023deformable` (RA-L 2023)
- [ ] `galassi2024attention` (ICRA 2024): pages
- [ ] `10896840` (T-MECH 2025): volume/number/final pages

After editing the bib, regenerate the publication pages:

```
pip install pybtex
python markdown_generator/pubs_from_my_bib.py
```

## Other

- [ ] `files/paper/Deformable_Linear_Objects_Manipulation_With_Online_Model_Parameters_Estimation-2.pdf` is a duplicate; can be deleted
- [ ] `images/kg.png` is 2.4 MB; a smaller version (e.g. 400 px wide) would load faster

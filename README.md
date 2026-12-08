# ONOS APC Journal Finder

Paste a paper title, keywords or abstract and get a ranked shortlist of journals from India's **One Nation One Subscription (ONOS) APC-supported journal list**.

Research Help Desk by Dr Naheem KT
Compiled by: Dr. Naheem KT, ARP Library, Pondicherry University
[ORCID](https://orcid.org/0000-0002-0623-8090) · [YouTube](https://www.youtube.com/@ResearchHelpDesk)

## Publish on GitHub Pages

1. Create a new public repository (for example `onos-apc-finder`).
2. Upload everything in this folder to the repository root (`index.html` must be at the root).
3. Go to **Settings → Pages**. Under **Build and deployment**, set **Source: Deploy from a branch**, **Branch: main**, **Folder: / (root)**, then **Save**.
4. After a minute or two the site is live at `https://<your-username>.github.io/onos-apc-finder/`.

To place it inside your existing portfolio repository instead, copy `index.html` into a subfolder such as `onos-finder/` and link to `/onos-finder/` from your site.

## Update when ONOS revises the list

1. Download the new CSV from <https://onos.gov.in/apc-support>.
2. Replace `data/APC_Journal_Titles.csv` (or pass the new file: `python build.py new.csv`).
3. Run `python build.py`. This regenerates `index.html`.
4. Commit and push `index.html` and the CSV.

## Files

| File | Purpose |
|---|---|
| `index.html` | The finished site (self-contained, data embedded) |
| `src/template.html` | Page design and search code, with a data placeholder |
| `build.py` | Rebuilds `index.html` from the CSV |
| `data/APC_Journal_Titles.csv` | ONOS list downloaded 08-12-2026 (951 journals) |
| `.nojekyll` | Tells GitHub Pages to serve files as they are |

## Notes

- Matching uses journal titles, subject areas and publisher only. Check each journal's aims, scope and current ONOS eligibility before submitting.
- The page loads two Google Fonts and falls back to system fonts if they are unavailable.

# Sprint 04 content review

## Content prepared on 5 December 2026

- Corrected the professional identity to **Professor of Astronomy**, following the owner's explicit correction, and made the homepage name-led.
- Expanded People with four completed doctoral theses, Madrid co-supervision, earlier doctoral mentoring, individually sourced Warsaw researchers and four former postdoctoral colleagues.
- Expanded Outreach to 28 public archive entries, with language and audio/video editions paired and a professional conference talk listed separately. The section review added Astronarium 193, KCW 29, a CORDIS written interview and WP Tech expert commentary; the opening now foregrounds the documented public lecture initiative.
- Replaced Software and Data placeholders with documented repositories, examples, licences, methods papers, data releases and access routes.
- Added a development roadmap and decision log and expanded the public source register.
- Reconciled the named current members and alumni with the group leader's confirmation: Anjitha and Feven have left; Szymon and Gursharanjit work within the shared group on Maciej Bilicki's projects; Victoria, Jan and Jakub remain active; Priyanka returned to CFT as a current member leading her own funded project.

## Local verification

- Quarto **1.11.9**, bundled Pandoc **3.10**. The official Quarto release archive's SHA-256 matched its published checksum.
- `python3 scripts/validate_site.py`: **passed**, including the complete render of 14 pages, local links and assets, Contact destinations, Research sections and bibliography checks.
- `python3 -B scripts/test_validate_site.py -v`: **20 tests passed**.
- `git diff --check`: **passed**.
- Editorial and agent instruction Markdown files were not included in the generated site.
- Bibliography sources, citation identifiers, existing assets and research-project descriptions are unchanged by this increment.

## Remaining work and verification limits

- Named group membership and project roles were confirmed by the owner on 5 December 2026. Individual profile wording can be refined during the section-by-section review; no departure/return dates or details of Priyanka's grant have been inferred.
- The existing downloadable CV is a historical document. Its older mentoring dates need a separate audit; this increment does not silently rewrite them.
- The archive is not an exhaustive list of every media appearance. Some source records were verified through publisher metadata or indexed subtitles; video playback was not checked. The owner previously supplied the recent Astronarium recording and confirmed participation. The unmatched CosmoVerse recording link is now held in the source register; the public page links to the verified programme and conference archive.
- No new original simulation images or movies were transferred from the local catalogue in this increment.
- **Responsive visual QA remains incomplete.** The installed local Chromium wrapper had no browser executable; downloading the Playwright browser returned an unavailable-site response. The connected browser could not access the local preview. No desktop/mobile screenshot or visual regression success is claimed.

## Release approval — 5 December 2026

The owner approved locking the recent updates and publishing them. The public content at `640f7f5` is the approved release scope. Only release bookkeeping is added after that revision. The previously recorded verification limits and later editorial tasks remain visible above. PR #4 records the final validation, squash merge and Pages deployment evidence as those steps complete.

# Website development

Use Quarto 1.11.9 with its bundled Pandoc 3.10 and Python 3.10 or later. The validator uses the Python standard library.

```sh
quarto --version
quarto pandoc --version
quarto render
quarto preview
python3 scripts/validate_site.py
python3 -B scripts/test_validate_site.py -v
```

Run these commands from the repository root. `quarto render` builds `_site/`, and `quarto preview` starts a local preview. The validator runs a complete render, checks its diagnostics, and inspects the generated pages, links, assets, Contact destinations and bibliography. It checks external Contact URL formats offline. Remote service availability can be checked separately.

After a successful build, run the regression tests to exercise the validator against disposable copies of the generated site.

Keep website source pages in `.qmd` files and shared shortcodes in `_variables.yml`. The render configuration limits public pages to `.qmd` sources. Keep `_site/` and `.quarto/` out of commits. When adding a publication, update the expected entry count in the validator alongside the bibliography change and preserve existing citation identifiers.

Check the current revision and working tree, then create a development branch from the intended base. Run the validator locally, push the branch and open a draft pull request targeting `main` for review. Pull requests run a read-only validation workflow. The Pages workflow validates the site again before uploading the artifact, and its deployment job runs on `main` only. Obtain approval before merging or deploying.

## Maintaining the featured vacancy

Home and People include the same `_vacancy.md` record. Keep the research description, scientific contact and general vacancies link in `supervision.qmd` independent of that record.

1. Check the original institutional notice and the open positions list. Record the sources, check date and next review in `EDITORIAL_SOURCES.md`. Recheck before release, near the deadline and on the next working day. Check for withdrawals and extensions.
2. For a Warsaw call with a date-only deadline, edit the link, role, reference, short description and ISO date in the template. Verify the optional `.notice-documents` link, page number and guidance against the current notice or remove that span. The date supplies both the displayed deadline and the final day in Europe/Warsaw. For a different time zone or a time-specific cutoff, adjust and test the rule before featuring the call.
3. On withdrawal or closure, replace the contents of `_vacancy.md` with `<!-- No featured vacancy -->`. For an official extension, verify the new date before updating the record. Use a reviewed PR in either case. The browser hides expired notices even between releases. It cannot detect an early withdrawal or a change to the institutional notice.
4. Run the normal checks above. To exercise both sides of the actual deadline in Chromium, run `python3 -B scripts/test_vacancy.py -v` with Python Playwright and its Chromium installed. The check runs against the local build and supports a custom executable via `CHROMIUM_PATH`. With scripts disabled, Home points to the institutional vacancies index. The general enquiry route always works.

## Updating the public CV and project records

1. Edit the facts and edition date in `cv.qmd`. For grants, update `awards` in `_variables.yml` and check both the CV and Projects. Verify roles, dates and identifiers with the funder. Check acknowledgements before attributing a paper. Keep award announcements distinct from grant periods. Review the LUCID heading when the public record gives a start date.
2. Install Python Playwright, Chromium and the Liberation Sans and Serif fonts for local PDF creation. The browser may also be supplied via `CHROMIUM_PATH`. From the repository root run

   ```sh
   quarto render
   python3 -B scripts/build_cv.py
   python3 -B scripts/validate_site.py
   python3 -B scripts/test_validate_site.py -v
   python3 -B scripts/test_vacancy.py -v
   ```

3. Open the download from the rendered CV. Inspect both A4 pages, the order, contact links, project anchors and grant records. The generator prints the rendered CV offline with `scripts/cv-print.css` and absolute website links. Commit the updated `assets/W_Hellwing_CV.pdf` and `scripts/cv.sha256` together with the sources. Preserve the historical PDF at its original path.
4. The standard validator checks a combined digest of the rendered CV main content, print stylesheet and published PDF. This catches stale downloads in CI without installing a browser there. Regenerate after changes to those inputs. After publication check the live download against the approved file.

## Maintaining the bibliography

1. Compare [ADS](https://ui.adsabs.harvard.edu/search/q=orcid%3A0000-0003-4634-4442), [ORCID](https://orcid.org/0000-0003-4634-4442), arXiv and the publisher. Confirm authorship, including consortium bylines. Check volume, issue, pages or article number, year, DOI, arXiv ID and available bibcodes. Check conference contributions individually.
2. Edit `pubs.bib`. Retain the key and eprint when updating a preprint to its published record. Keep the final ADS URL when verified. Use a descriptive stable key if the bibcode is uncertain. Use explicit journal names for Pandoc. For new entries, keep the one-line entry header and reverse chronological order.
3. For two existing keys describing the same paper, retain both in the source and register the published key and alias in `scripts/publications.lua`. Check the shared arXiv identifier. When a publisher URL hides a separate eprint in Pandoc, record the latter in the filter's `preprints` table. Inspect the displayed category and both links.
4. Run `cp pubs.bib pub.bib` for the compatibility copy. Update the date and coverage on Publications, list changes in `EDITORIAL_SOURCES.md` and adjust the key and entry counts in `scripts/validate_site.py` by the documented differences. Add any new Research DOI and its stable key to `RESEARCH_PAPERS`.
5. Run the full validator and `python3 -B -m unittest discover -s scripts -p 'test_*.py' -v`. Install Python Playwright and Chromium for the optional browser suites. Check the older links, the new DOI and year, filters, keyboard navigation and a mobile research route. Inspect the live versions again after an approved release.

## Discovery and release checks

Give every page a short, specific title and a description. Use `description-meta` when the description would repeat the visible introduction. Quarto adds the site name to the browser title. Avoid repeating it in the homepage `pagetitle`.

Quarto generates the canonical links, social tags and robots.txt. The post-render step puts the name first in the homepage title, updates sharing previews and writes the sitemap from canonical URLs. It omits unreliable checkout dates. Keep the website verification tag on Home. When public identity details change, update the JSON-LD in `index.qmd` and `about.qmd` and the visible links together. Edit the sources and run a complete render.

Run the following checks after installing Python Playwright and its Chromium browser, or set `CHROMIUM_PATH` to an existing executable.

```sh
python3 -B scripts/validate_site.py
python3 -B -m unittest discover -s scripts -p 'test_*.py' -v
git diff --check
```

Check for skipped browser suites. The offline checks cover metadata and website links. Browser tests simulate navigation, downloads, search, filters, a narrow viewport and the Warsaw deadline transition. Check external destinations directly, especially application instructions, the two course syllabuses and readings, a dissertation, an example notebook and a recording.

After an approved merge, match the Pages run to the production revision. Compare the public title, canonical address, description and sharing image with the review copy. Check the sitemap, robots.txt, search, old anchors, PDF and all five routes in [the roadmap](ROADMAP.md#release-and-upkeep). Record the evidence and any limitations in the PR before signing off. Search rank is outside the release checks.

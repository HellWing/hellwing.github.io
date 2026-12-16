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
2. For a Warsaw call with a date-only deadline, edit the link, role, reference, short description and ISO date in the template. The date supplies both the displayed deadline and the final day in Europe/Warsaw. For a different time zone or a time-specific cutoff, adjust and test the rule before featuring the call.
3. On withdrawal or closure, replace the contents of `_vacancy.md` with `<!-- No featured vacancy -->`. For an official extension, verify the new date before updating the record. Use a reviewed PR in either case. The browser hides expired notices even between releases. It cannot detect an early withdrawal or a change to the institutional notice.
4. Run the normal checks above. To exercise both sides of the actual deadline in Chromium, run `python3 -B scripts/test_vacancy.py -v` with Python Playwright and its Chromium installed. The check runs against the local build and supports a custom executable via `CHROMIUM_PATH`. With scripts disabled, Home points to the institutional vacancies index. The general enquiry route always works.

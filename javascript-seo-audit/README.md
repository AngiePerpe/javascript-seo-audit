# JavaScript SEO Audit: technical details

[Start with the main README](../README.md) for the downloads, checklist, installation steps, and example requests.

## Folder contents

- `SKILL.md`: audit instructions for the AI assistant.
- `references/`: the 30 checks, tools, glossary, developer handoff template, ticket examples, and sources.
- `assets/JavaScript_SEO_Audit_Manual_2027_Edition.xlsx`: the Excel workbook. Use your own copy for audit results.
- `scripts/quick_check.py`: the optional initial-HTML checker.

## Run the optional checker

You need Python 3. No extra Python packages are required. From the repository's main folder, run:

```sh
python javascript-seo-audit/scripts/quick_check.py --json https://example.com/
```

Replace the example URL with a page you are authorized to check. On systems where Python is named `python3`, use that command instead. If you have extracted only the skill download, open the folder containing `SKILL.md` and run `python scripts/quick_check.py --json https://example.com/`.

The checker requests the page, follows redirects, and reads robots.txt. It reports initial-HTML signals such as status codes, canonical tags, indexing instructions, links, images, and structured data. It does not run JavaScript or access Search Console.

Use explicit HTTPS URLs. Avoid credentials or private tokens in URLs or shared reports. If a site blocks the request, use the guided checks instead.

## Reading the results

Every flag needs checking against the relevant browser or Google test. A missing element in initial HTML may appear after JavaScript runs.

Robots.txt parsing is approximate. Rules for resources hosted on another website are listed as unchecked; unavailable robots.txt data is not proof of crawl permission. The script does not check every indexing instruction or tell you which canonical Google selected.

## Keep the files together

Install or copy the whole `javascript-seo-audit` folder, including its references and workbook. Copied and uploaded versions do not automatically update when this repository changes. Download a new version when needed and preserve your own audit records.

## Author and license

Created by Angie Perperidou (AngiePerpe). [Connect with me on LinkedIn](https://www.linkedin.com/in/angieperpe/).

The original files are provided under the [MIT License](LICENSE). [Supporting sources](references/sources.md) and linked third-party resources retain their own terms.

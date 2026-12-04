# JavaScript SEO Audit

Use this skill to make Claude or ChatGPT guide you through a JavaScript SEO audit while you work with the **JavaScript SEO Audit Manual, 2027 Edition (checklist)**.

Follow the checklist to document your steps, see which tools you need, and understand how to use them. The skill helps you understand each check, review evidence, record findings, and write clear tickets for developers.

The skill guides Claude or ChatGPT to help you record findings, priorities, and next steps in your checklist. This gives you a ready-made action plan to share with stakeholders and track developers’ progress.

Created by Angie Perperidou ([@AngiePerpe](https://github.com/AngiePerpe)).

## Start here

1. [Download the skill as a ZIP](https://github.com/AngiePerpe/javascript-seo-audit/raw/refs/heads/main/downloads/javascript-seo-audit.zip).
2. [Open the checklist](https://docs.google.com/spreadsheets/d/1sPs0p3r5vASQkK__fbLvKV1ECod-VUxj/edit) and make your own copy. You can also use the Excel workbook included in the download.
3. Add the skill to your assistant using the instructions below.
4. Open your copy of the checklist alongside the assistant and start with the example request below.

## What is this skill?

A skill is a set of instructions and supporting files that teaches an AI assistant how to carry out a task. This one gives it the audit steps, testing guidance, definitions, and ticket templates for JavaScript SEO.

It is for marketers, SEOs, website owners, and developers who want to understand what to check and how to explain their findings.

## How the checklist and skill work together

The checklist contains the checks, testing instructions, and space to record your results. Keep it open so you can read the check the assistant refers to and follow the steps.

The assistant guides you through it, one section at a time. It explains unfamiliar terms, helps interpret the evidence you provide, and helps you decide what needs fixing or further investigation. You do not need to read the entire manual before starting.

If Claude or ChatGPT has access to edit your checklist, it can record the findings directly. Otherwise, it provides the entries for you to add.

The online checklist and the included Excel workbook are separate copies. Changes do not automatically carry over between them.

## A look inside the checklist

Use these tabs alongside Claude or ChatGPT as you work through the audit. Click a screenshot to view it at full size.

### Follow the audit checks

The **Audit Checklist** tab shows what to check, how to test it, and what a passing result looks like. The skill guides you through those checks and helps explain the evidence.

[![Audit Checklist tab showing the check IDs, testing steps, and pass criteria](docs/images/audit-checklist.png)](docs/images/audit-checklist.png)

### Record findings and plan the work

The **Findings** tab is where you record confirmed issues, expected results, evidence, priorities, and status. Claude or ChatGPT can help turn your findings into entries for this action plan. The row shown here is a fictional example, not a result from a real audit.

[![Findings tab showing an example issue, expected result, evidence, priority, and status](docs/images/findings.png)](docs/images/findings.png)

<details>
<summary>See the tools and testing guidance</summary>

The **Tools & Learning** tab explains which tools to use, how to use them, and the limitations to keep in mind when reading their results.

[![Tools and Learning tab showing audit tools, instructions, limitations, and resource links](docs/images/tools-and-learning.png)](docs/images/tools-and-learning.png)

</details>

## Detailed guide

I’m preparing a detailed guide on how to use the skill with the checklist. It will be published on [my Substack](https://angieperpe.substack.com/). I’ll add the article link here when it is ready.

## Add the skill to your assistant

### Claude on the web or desktop

1. Download the ZIP linked above. Keep it zipped for upload.
2. Open **Customize > Skills** in Claude.
3. Choose **+ > Create skill > Upload a skill**, then select the ZIP.
4. Turn the uploaded skill on. Enable code execution and file creation in Settings if needed.

If the upload option is missing, check your account or organization settings. See [Claude's current skills instructions](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for details.

### Other assistants

Use your assistant's supported skill installer and select the whole `javascript-seo-audit` folder from this repository. Keep its references and workbook together. Uploading the ZIP into an ordinary chat is different from installing it as a reusable skill.

A [download with the .skill extension](https://github.com/AngiePerpe/javascript-seo-audit/raw/refs/heads/main/downloads/javascript-seo-audit.skill) is also available for assistants that accept that format. It contains the same files as the ZIP.

## Start your audit

After adding the skill, open a new chat and say:

> Use the javascript-seo-audit skill to help me audit my website: [your website URL]. I have the checklist open. Start by helping me choose which pages to check, then guide me through the checks one section at a time. Explain unfamiliar terms as we go.

The assistant will ask about your website, the page types you want to check, and whether you have Google Search Console access. Search Console is Google's tool for checking how your site appears in Search.

You can also ask for a specific check or a retest:

> Help me compare the page's original HTML with what appears after JavaScript runs. Tell me what evidence you need before we call anything an issue.

> A developer has fixed this issue. Help me repeat the relevant checks and record the result.

## What you will work through

The 30 checks cover rendering, indexing, links, content, images, structured data, international signals, performance, and checks after a fix.

Record a result for each check: **Pass**, **Issue**, **Needs review**, **Pending**, or **N/A**. The assistant helps you prioritize confirmed problems and prepare developer tickets with evidence and clear retest steps.

Some checks need you to open a browser or run a Google test and share the result. The skill does not give the assistant access to your accounts. If it cannot run a test itself, it should explain what you need to do.

## Do I need coding knowledge?

You can follow the guided audit without writing code. Some checks involve inspecting HTML or using browser tools; the assistant explains what to look for.

An optional Python checker takes a first look at the HTML a website sends before JavaScript runs. You do not need to run it to use the checklist. [Read the technical details](javascript-seo-audit/README.md) if you want to use it.

## What is included?

- The skill instructions and six reference guides.
- The 2027 Excel workbook with the checklist, findings log, tools, glossary, developer handoff, and sources.
- The optional Python checker.

## A note on results

A difference between the original and rendered page is a reason to investigate. It is not automatically an SEO problem. Keep evidence of what you tested; passing the checks does not guarantee indexing or more traffic.

## About the author

Created by **Angie Perperidou (AngiePerpe)**. [Connect with me on LinkedIn](https://www.linkedin.com/in/angieperpe/).

## Sources and license

The manual draws on Google's official JavaScript SEO documentation and Sitebulb's JavaScript SEO training. [See the sources](javascript-seo-audit/references/sources.md).

Original code, skill instructions, reference text, and the included workbook are available under the [MIT License](LICENSE). You may use, modify, and redistribute them, including commercially, while retaining the copyright and license notice. Linked third-party resources keep their own terms.

## If this helps you

The skill and checklist are free. Use them, adapt them, and share them under the MIT license. If you find them useful, a link back to [my newsletter](https://angieperpe.substack.com/) is appreciated.

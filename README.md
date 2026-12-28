# Design Skill for Canva

**Community Edition v3.1.0** · Independent project · [Portable instructions](design-skill-for-canva.txt) · [Privacy](PRIVACY.md) · [License](LICENSE)

Give an AI assistant instructions for building editable Canva designs, from Etsy invitations and printable planners to social graphics and matching collections. The assistant chooses how to split the artwork into layers, keeps customizable copy in native Canva text boxes, and checks the rendered pages when it has access.

**No fixed canvas size.** Give a size if you have one. Otherwise the assistant chooses a format for the product, audience and destination, explains the choice and preserves existing dimensions on edits. Matching products can have different dimensions.

> Use $design-skill-for-canva to create a coordinated welcome sign and raffle ticket for a US baby shower. Pick a size for each, reuse my uploaded illustration, and make each personalization field editable. Check the print resolution and tell me what still needs a Free buyer test.

## What changed in 3.1

Start with a short brief. You can leave the creative decisions to the assistant.

> Use $design-skill-for-canva to make an editable museum sleepover invitation for families. Make it feel like sneaking in after closing time.

The assistant might use a flashlight beam to reveal half a dinosaur skeleton, then put the title in the light and group the date and venue like the details on an admission ticket. It should tell you the idea briefly, then build and review it. Say “show me the direction first” if you want to approve before production.

- **Creative direction.** The [art direction guide](references/design-principles.md) translates references into choices about crop, type, composition, materials and what to leave out. Label a failed attempt or favorite detail if the distinction matters. You can ask for critique without changing the design.
- **Canva editor first.** The assistant starts with a blank canvas or your chosen source. It skips Canva Create with AI, Magic Design, automatic template selection and equivalent connector generation unless you explicitly request that method. Separate artwork generation, Canva Code and supported connector operations remain available. This is an instruction to the assistant. It does not change your Canva settings or remove tools from your account.
- **Visual review.** The assistant [compares the actual result](references/visual-critique.md) with the intended reading order at small and use sizes, corrects visible problems and inspects the revision. Expect a short account of what was built, what changed and what could not be verified. Ask “Would another border help?” for a recommendation. Ask “Add the border” for an edit.
- **Optional taste notes.** The [visual taste library](references/visual-taste.md) offers twelve approaches and their pitfalls. You can ask to save, inspect, revise or forget a design preference for a specific project type in a private local file. A one-off correction applies to the current job. Personal taste notes and asset reuse are independent.

[Set up browser control](#quick-start) for hands-on work. A chat with only a whole-design generator can still provide an art direction, copy and a layer plan. It must identify the missing editor step. The portable edition follows the same creative workflow within the host's available tools.

## Production tools and reusable assets

**Start fresh unless the brief calls for reuse.** One set of 30 Christmas tags can share an alphabet, a sprig of holly and a layout. The next poster starts from its own brief. You can also point to one detail in a previous design or explicitly save selected assets to a private catalog. No signup or shared component library is required. See [how reuse works](references/reuse.md).

> Make 30 Christmas name tags from my CSV. Use one original stitched alphabet for this order only. Preserve repeated names. Show me the longest and shortest names, then check the full batch and prepare US Letter sheets at actual size.

| What you want | How the skill handles it |
| --- | --- |
| Illustrated names | [Extract artwork](references/lettering.md) from transparent sheets. Compose PNG words or place separate letters. Use native text when buyers need to type. A separate experimental tool traces an original silhouette into a single-color TrueType font. |
| Personalized sets | [Check CSV rows, preserve duplicates and fit the names](references/batch-and-planners.md). For fixed print files, fill one blank field and arrange cut-size pages on larger sheets without scaling. |
| Decorative details | [Create matching components](references/art-studio.md), SVG repeats and scalloped outlines. Check seams, crop edges and editability. |
| Clickable planners | [Map visible tabs to pages](references/batch-and-planners.md#navigable-planners) and verify PDF destinations. |
| Polls, RSVPs and activities | [Choose a native form or Canva Code](references/interactive.md). Try ten offline activities, including a quiz, a [matching game](references/games.md), a timer and a calculator. Shared results require a live setup and a separate test. |
| Product previews | [Review exact artwork](references/showcase.md) in print and phone mockups, timed slides and a responsive event page. Check final motion and site behavior in Canva. |

The optional scripts run locally. They cannot edit an account, install a font in Canva or publish a website. Live work uses the connected assistant's available tools and your authorized session. Check [buyer access](references/free-pro-audit.md) on the delivered product before advertising Free compatibility.

### Try the activities without a Canva account

From the skill folder, run these commands in a macOS or Linux shell with Python 3.10 or newer. They use the standard library and fictional data.

```sh
JOB="$(mktemp -d)"
python3 scripts/components.py inventory examples/names.csv --upper
python3 scripts/experience.py examples/party.json "$JOB/party"
printf '%s\n' "$JOB/party/preview.html" "$JOB/party/canva-brief.md"
```

Open the printed HTML path in a browser. The poll counts taps on one screen and the RSVP sends nothing. Switch activities to reset. Edit a private copy of [the activity data](examples/party.json) to try another theme or a single card. The build brief explains which controls to set up and test in Canva. Keep client files outside the skill folder. For image, font and PDF processing follow the [dependency setup](#optional-local-print-checks).

## Production workflow

The skill focuses on production in Canva. It works with your authorized editor and official connector. Keep general product research in your planning workflow. See the [change history](CHANGELOG.md).

| Stage | How it works |
| --- | --- |
| Before Canva | [Preflight](references/preflight.md) checks dimensions, artwork requirements, rights and intended buyer tasks before generating art. |
| In Canva | Build one native proof, check every intended field and reuse approved art across a collection. |
| After interruption | [Resume from a private record](references/collection-record.md). Reconcile uncertain jobs with Canva before retrying. |
| Before delivery | [Measure the actual proofs](references/automated-checks.md), inspect flagged areas and simulate the authorized buyer journey. |

### Try the included example

In a local checkout, run the following read-only commands. No account connection is needed for these examples.

```sh
python3 scripts/project.py examples/collection.json plan
python3 scripts/qa.py contrast '#343D29' '#FFF4DD'
python3 scripts/qa.py layout examples/boxes.json
```

The [sample collection](examples/collection.json) has three outputs. The 3.5 × 2 inch ticket needs 1050 × 600 pixels at 300 PPI. The 18 × 24 inch sign uses a separate 150 PPI target. The story is measured in screen pixels. The example flags two pending rights checks and deliberately returns 1. Resolve permissions before release. Templates still need separate buyer testing.

### Continue a batch

Copy the sample JSON outside the repository into a private working folder and replace its contents with your actual plan. Use a separate record per release. Include only authorized IDs and notes. The assistant can update this record at creation and inspection milestones. Recovery requires that you retain the file and grant the next session access. It never creates a design by itself.

> Resume the collection from my private project record. Check whether the sign that timed out already exists in Canva. Leave checked designs alone. Report unresolved jobs before retrying.

### Quality tools

Run `python3 scripts/qa.py --help` for six offline modes. Image comparison and transparency use Pillow. PDF link checks use pypdf. Color, geometry and package checks use only Python. Keep manifests and link lists outside buyer folders. The sample [box list](examples/boxes.json) uses real coordinates in one consistent unit. The [package example](examples/package.json) illustrates a custom allowlist and illustrative limits. Verify applicable marketplace limits for the actual product.

| Host | Setup and evidence |
| --- | --- |
| Codex | Install the folder below. The connector preview and print check were exercised on a private invitation. Editing, browser control and plan access depend on the session. |
| Claude or Gemini | Attach the portable instructions to a private chat or add them to the host's supported instruction area. Ask it to confirm available Canva and browser tools first. Live operation on these hosts is untested. |
| Chat without tool access | Use the full prompt for planning, manual inspection and recovery checklists. No account access is granted. |

## Quick start

**Want the assistant to work inside Canva?** Use an assistant with browser or computer control enabled. This download provides instructions. It cannot enable browser control, sign in or install an integration for you.

1. **Load the skill.** In Codex, install it as described below and start a chat with `$design-skill-for-canva`. In another assistant, attach [design-skill-for-canva.txt](design-skill-for-canva.txt) or paste its contents and say “Follow these instructions.” Use a private chat for private designs.
2. **Connect the right workspace.** Open [Canva](https://www.canva.com/) in the browser your assistant can control. Sign in yourself and select the intended team. Open your design or folder, or start from Home for a new project. If prompted, grant access only to the intended tab or session. If the assistant uses a separate browser, complete sign-in there when it hands control to you. Never paste passwords or security codes into chat.
3. **Describe the job.** Give the design title or authorized link when applicable, intended use, any fixed sizes, buyer plan and desired outputs. Say whether the assistant may edit a copy or should only inspect. Try the read-only example first.
4. **Check the handoff.** Expect the assistant to identify the workspace, explain what it could inspect and report actual results. If it cannot see the editor, a link alone will not give it control.

### Try a read-only check

> Follow Design Skill for Canva. Use the open Canva tab. Confirm the design title and page count, then audit this invitation for Etsy buyers on Canva Free. They need to change the name and date and download PDF Print. Report premium and unknown items by page. Do not change, publish or share anything.

### Create and check a product

> Use the Canva editor to make a 5 × 7 inch editable invitation for Canva Free buyers. Use my uploaded fox artwork. Make separate A4 and US Letter print layouts. Inspect all three layouts and export the two print PDFs. Keep the master private and report any checks you could not complete.

| Access available | What to expect |
| --- | --- |
| Browser control | The assistant can operate the visible editor and inspect rendered pages within your permissions. |
| Official Canva connector only | Use supported, authorized operations that preserve editability. Full-layout generation is off by default. Some layer details or buyer checks may remain unknown. |
| Chat only | Get a plan or manual checklist. Redacted screenshots support a limited visual review. |

### Test the buyer experience

Editable Etsy templates default to Free buyers. This is a guided audit using available tools. It cannot automatically identify every premium item from a screenshot or a seller's Pro account.

1. Use a separate authorized Canva Free workspace with no trial, paid team access or previous licenses covering the design. Confirm the plan. A private window alone does not establish this.
2. Open the actual template link from your buyer instructions. Confirm it creates a copy. Stop if it opens the master for editing.
3. Change each type of customizable field and test every advertised operation. Download every promised format and check every page for watermarks, substitutions or payment prompts. Repeat for each size.
4. Report the tested version, date and results without sharing private account details. Recheck after changes.

**Verified Free-compatible** requires a successful Free buyer test and a complete review. A clean seller-only review is **provisional**. Missing evidence stays **unverified**. A required payment or failed action is flagged separately. For premium templates, request a buyer disclosure. Finished PDFs are checked as files. A PDF containing a template link still needs the buyer test.

## Use as a skill

For assistants that load SKILL.md, place this repository in a skill directory named `design-skill-for-canva`. Keep references, examples, assets, scripts and requirements.txt alongside SKILL.md. For a fresh Codex installation with the default skills path, run

```sh
git clone https://github.com/tnkling/design-skill-for-canva.git ~/.codex/skills/design-skill-for-canva
```

For an existing clean clone of this repository, check for local changes first and update with `git pull --ff-only` inside that clone. For a manual installation, keep a backup of local customizations and replace the whole skill folder. Start a new chat and invoke `$design-skill-for-canva` with your brief. The old command was `$canva-designer`. Move that skill folder to `design-skill-for-canva` when upgrading and update any saved prompts. Do not leave both active. Older releases retain their original names. For a Git installation, update the remote with `git remote set-url origin https://github.com/tnkling/design-skill-for-canva.git` if needed.

The [entry point](SKILL.md) loads relevant [guides](references) by task. The [plain-text edition](design-skill-for-canva.txt) bundles every guide for assistants without skill folders. It works as instructions within the capabilities and context limits of your host. It does not install the Python tools.

## Optional local print checks

The [production guide](references/print-production.md) explains physical trim, bleed, digital pixels and raster placement. Run commands from this repository using Python 3.10 or newer. The sizing utility needs only the standard library.

```sh
python3 scripts/check-resolution.py --size 210 297 --unit mm --bleed 3 --ppi 300
python3 scripts/check-resolution.py --size 16 20 --unit in --pixels 3600 5400 --fit cover --ppi 300
python3 scripts/check-resolution.py --size 1080 1920 --unit px --pixels 1080 1920
```

The second example fills a 16 × 20 inch frame after cropping. It reports 225 PPI and flags the shortfall. Change the target for your printer or use case. The tool cannot recover detail from upscaled artwork.

For artwork, font and PDF tools, install the optional dependencies in an isolated environment. Use its Python executable for the guide commands. On macOS or Linux, for example,

```sh
python3 -m venv ~/.cache/design-skill-for-canva-v3
~/.cache/design-skill-for-canva-v3/bin/python -m pip install -r requirements.txt
~/.cache/design-skill-for-canva-v3/bin/python scripts/validate-pdf.py proof.pdf --size 8.5 11 --unit in --pages 1 --ppi 300
```

Use the path to your own exported file and intended trim. Results are JSON. Exit code 0 means the requested measurements passed, 1 flags items for review and 2 indicates an input or inspection problem. Page size checks allow half a PDF point of rounding. The reader may fall back to the page boundary when there is no explicit trim box. It assumes conventional 72-unit inches and reports raster placements, including ones that might be masked. Review unusual page scales, printer marks, cropping, font appearance, editable layers and buyer permissions separately. No script can certify a template from a PDF alone.

## How it chooses a layout

| Buyer needs | Workflow |
| --- | --- |
| Consistent artwork across different formats | Asset-first by default. Reuse identical illustration files in each composition. |
| Personalization over one continuous scene | Keep the artwork together and layer editable text above it. |
| Independent control of individual parts | Use separate objects and verify any promised color controls. |

A movable illustration can still have fixed colors. The assistant should verify each promised customization before delivery and report any checks it could not perform.

## Connect Canva

Use the official Canva connection offered by your assistant. Sign in to your own account and review permissions. [Canva's Model Context Protocol server](https://www.canva.dev/docs/apps/mcp/) exposes tools to supported assistants. The host determines which tools are available. This project runs no server and installs no connector. Browser access is separate and helps with placement and visual review. Follow [Canva's MCP usage policy](https://www.canva.dev/docs/apps/mcp/usage-policy/).

## Try these workflows

- **Editable product** — Make a buyer-editable invitation and an instruction PDF linking to a template copy. Keep the master private.
- **Finished downloads** — Copy my existing print into A4 and US Letter. Export each as PDF Print and check page sizes. Keep the original unchanged.
- **File organization** — Audit my Etsy folder, suggest a structure by collection and product, and show duplicates before moving anything.

## Community Edition

Original project materials, including the optional utilities, by [tnkling](https://github.com/tnkling) are available free under [Creative Commons Attribution 4.0 International](LICENSE). You can adapt, redistribute and sell the licensed materials with attribution. When sharing them, retain applicable notices, link to the license and indicate changes. Example credit for a modified copy follows.

> Adapted from [Design Skill for Canva by tnkling](https://github.com/tnkling/design-skill-for-canva), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include custom workflow instructions.

Future separately created Pro features may be offered under separate paid terms. No paid edition is included here. Those terms cannot withdraw the permissions already granted for this edition. See [rights and independence](DISCLAIMER.md) for design outputs and third-party materials.

[Privacy](PRIVACY.md) · [Security and private reports](SECURITY.md) · [Contributing](CONTRIBUTING.md)

# Design Skill for Canva

**Community Edition 3.2.0** · Independent project by [tnkling](https://github.com/tnkling) · [Downloads](https://github.com/tnkling/design-skill-for-canva/releases/latest) · [Privacy](PRIVACY.md) · [Licensing](#licensing)

Give your assistant a short brief. It chooses a direction, prepares the artwork and, when it has browser control, builds the design in Canva and checks the result. The default is manual assembly with editable text. Canva's whole-design AI generator is opt-in.

## Quick start

**Choose one download.** No terminal, Python or API key is needed to try the instructions.

| Where you work | What to do |
| --- | --- |
| A chat that accepts text files, such as ChatGPT, Claude or Gemini | [Download the chat instructions](https://github.com/tnkling/design-skill-for-canva/releases/latest/download/design-skill-for-canva.txt). Attach the TXT to a new private chat. Say “Follow the attached Design Skill for Canva for this conversation.” |
| Codex or another assistant that loads SKILL.md | [Download the skill ZIP](https://github.com/tnkling/design-skill-for-canva/releases/latest/download/design-skill-for-canva.zip). Extract it once and follow the [folder setup](#use-as-a-skill). |
| Already inside the extracted folder | You have both formats. Attach design-skill-for-canva.txt or install this folder. Keep the other files together. |

### 1. Check what your assistant can do

Paste this in the same chat. In Codex start the prompt with `$design-skill-for-canva`.

> I'm new to Design Skill for Canva. Run the setup check. Tell me which version you loaded, what you can do here and the next step for an editable design. Don't open Canva or change anything.

Expect a short answer covering browser control, the Canva connector, image generation and local files. An available tool still needs the right account and permissions. If the assistant cannot identify this edition, attach the complete text again or verify the installed folder. A short context limit or truncated attachment can omit guides. Never assume the assistant read them.

### 2. Try it without an account

> Give me one creative direction for an editable museum sleepover invitation for families. It should feel like sneaking in after closing time. Choose the size and explain what parents can edit. Stop before making any files.

A useful answer names the main visual idea, where the title and details go, and which fields stay editable. For example, a flashlight beam might reveal a dinosaur skeleton and make space for the title. This is a planning exercise. No Canva account is needed.

### 3. Build your first design

**If you have chat only**, ask for a Canva assembly guide with layer order, editable fields and placement instructions. You can build it yourself or switch to a browser-enabled assistant. In a new chat, repeat the setup check and paste the original brief and chosen direction. A new session may have no access to the earlier discussion.

Open [Canva](https://www.canva.com/) in the browser the assistant controls. Sign in privately and select the intended workspace. If the assistant has a separate browser, sign in there when prompted. Grant only the access you intend. Never send a password, cookie or sign-in code through chat.

> Build that invitation in a new private Canva design. Use fictional details, put date, time and location in separate editable boxes and aim for Canva Free buyers. Check the layout at phone size and test a longer location. Give me the owner link and tell me what you verified. Don't publish or share it.

A successful handoff includes the saved design, what can be edited, a visual finding and any unresolved checks. Open the owner link and select a text field. If all the wording moves as one picture, ask the assistant to rebuild the affected text as native fields. See [buyer testing](#test-the-buyer-experience) before advertising Free compatibility.

## If something doesn't work

| What you see | What to do |
| --- | --- |
| The assistant only describes a layout | Check for browser control. A chat-only assistant can plan and critique a redacted screenshot. Pasting a Canva link does not grant editor access. |
| The Canva connector is available but the editor is missing | Use the [official connection](#connect-canva) for supported operations. A connector may have only a subset of tools. Full-layout generation stays off by default. |
| The browser opens a different account | Stop before editing. Sign in privately and confirm the team, file title and page. |
| An upload or creation times out | Check Uploads or Projects for the result before retrying. See [recovery steps](references/troubleshooting.md). |
| A Pro prompt appears | Skip payment. Identify the exact font, element or action. Ask for an alternative and retest the intended buyer workflow. |
| A skill or guide is missing | Check for a double folder after unzipping. Restart the assistant and run the setup check again. Local users can run the [offline check](#optional-local-tools). |

Live behavior depends on the host. Claude and Gemini have not been tested in a signed-in Canva session. A portable prompt cannot install tools or change account settings.

## Use as a skill

For a fresh Codex install, place the extracted **design-skill-for-canva** folder inside the user skills folder. On macOS and Linux use `~/.agents/skills/`. On Windows use `%USERPROFILE%\.agents\skills\` in File Explorer. Create missing folders if necessary. Follow the [Codex skills guide](https://developers.openai.com/codex/skills/) or your host's own skill location. Keep one active copy.

```text
.agents/
  skills/
    design-skill-for-canva/
      SKILL.md
      references/
      scripts/
      assets/
      … other included files
```

Start a fresh chat. Invoke `$design-skill-for-canva`. If it doesn't appear, restart Codex. Existing users with a working installation can update it in place. Back up local changes outside the skills folder first, then replace the whole folder. For a clean Git clone use `git pull --ff-only` inside the clone. Retire the old `canva-designer` command. To uninstall, move the skill folder out of the skills directory. Disconnect your Canva integration separately if desired. Projects and private working files remain in their original locations.

## Connect Canva

Use the official Canva connection offered by your assistant. Review the requested permissions and sign in to your account. [Canva's MCP server](https://www.canva.dev/docs/apps/mcp/) supplies supported tools. Browser control is a separate host capability. The download runs no server, installs no connector and grants no access. Review [Canva's MCP usage policy](https://www.canva.dev/docs/apps/mcp/usage-policy/).

## What can I make?

| Goal | Example request |
| --- | --- |
| Editable Etsy template | “Make a botanical invitation. Keep the artwork fixed and each buyer detail editable.” [Template guide](references/template-creation.md) |
| Finished files | “Make US Letter and A4 copies of this print. Check the exported page sizes and leave my original unchanged.” [Print guide](references/print-production.md) |
| Personalized batch | “Make a set of gift tags from my CSV. Keep duplicate names, check the longest one, then lay out print sheets.” [Batch guide](references/batch-and-planners.md) |
| Interactive invitation | “Design a poll and tell me where the answers go before publishing anything.” [Interactive guide](references/interactive.md) |
| Organization | “Audit this folder and suggest a structure. Don't move, delete or rename anything.” [Organization guide](references/file-organization.md) |
| Design critique | “Does the illustration compete with the title? Give me a recommendation without making changes.” [Visual review](references/visual-critique.md) |

**Start fresh by default.** One batch can reuse its own art. An unrelated brief starts independently. [Component catalogs](references/reuse.md) and [personal taste notes](references/visual-taste.md) are optional and separate. Keep customer details out of shared chats, generators and public issue reports. Review [privacy](PRIVACY.md) before using real orders.

## Test the buyer experience

Editable Etsy templates default to Free buyers. This is a guided audit using available tools. It cannot automatically identify every premium item from a screenshot or a seller's Pro account.

1. Use a separate authorized Canva Free workspace with no trial, paid team access or previous licenses covering the design. Confirm the plan. A private window alone does not establish this.
2. Open the actual template link from your buyer instructions. Confirm it creates a copy. Stop if it opens the master for editing.
3. Change each type of customizable field and test every advertised operation. Download every promised format and check every page for watermarks, substitutions or payment prompts. Repeat for each size.
4. Report the tested version, date and results without sharing private account details. Recheck after changes.

**Verified Free-compatible** requires a successful Free buyer test and a complete review. A clean seller-only review is **provisional**. Missing evidence stays **unverified**. A required payment or failed action is flagged separately. For premium templates, request a buyer disclosure. Finished PDFs are checked as files. A PDF containing a template link still needs the buyer test.

## Optional local tools

Skip this section for ordinary Canva work. Run commands from the extracted folder with Python 3.10 or newer. On Windows use `py -3` in place of `python3`. The first check uses only the standard library and makes no network requests.

```sh
python3 scripts/check-install.py
```

Look for **Core files OK** and the version number. This checks the local package, the portable instructions and a sample calculation. It cannot verify browser control, sign-in or a buyer's Canva plan. If a file is missing, replace the installation from a fresh ZIP. Do not add client files to the skill folder.

### Print and media checks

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
~/.cache/design-skill-for-canva-v3/bin/python scripts/check-install.py --media
~/.cache/design-skill-for-canva-v3/bin/python scripts/validate-pdf.py proof.pdf --size 8.5 11 --unit in --pages 1 --ppi 300
```

For Windows PowerShell, run the following inside the skill folder for optional media support.

```powershell
py -3 -m venv "$HOME\.cache\design-skill-for-canva-v3"
& "$HOME\.cache\design-skill-for-canva-v3\Scripts\python.exe" -m pip install -r requirements.txt
& "$HOME\.cache\design-skill-for-canva-v3\Scripts\python.exe" scripts/check-install.py --media
```

Use the path to your own exported file and intended trim. Results are JSON. Exit code 0 means the requested measurements passed, 1 flags items for review and 2 indicates an input or inspection problem. Page size checks allow half a PDF point of rounding. The reader may fall back to the page boundary when there is no explicit trim box. It assumes conventional 72-unit inches and reports raster placements, including ones that might be masked. Review unusual page scales, printer marks, cropping, font appearance, editable layers and buyer permissions separately. No script can certify a template from a PDF alone.

### Try the activities without a Canva account

From the skill folder, run these commands in a macOS or Linux shell with Python 3.10 or newer. They use the standard library and fictional data.

```sh
JOB="$(mktemp -d)"
python3 scripts/components.py inventory examples/names.csv --upper
python3 scripts/experience.py examples/party.json "$JOB/party"
printf '%s\n' "$JOB/party/preview.html" "$JOB/party/canva-brief.md"
```

Open the printed HTML path in a browser. The poll counts taps on one screen and the RSVP sends nothing. Switch activities to reset. Edit a private copy of [the activity data](examples/party.json) to try another theme or a single card. The build brief explains which controls to set up and test in Canva. Keep client files outside the skill folder. For image, font and PDF processing follow the [dependency setup](#print-and-media-checks).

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

## Licensing

**You can use the skill for paid work.** Making an original invitation with these instructions does not, by itself, require credit on the invitation or in your Etsy listing. If you distribute material from this project, the following terms apply to the original material offered by [tnkling](https://github.com/tnkling) from version 3.2 onward.

| Material | Terms when distributing it |
| --- | --- |
| SKILL.md, portable TXT, guides, documentation, examples and other project material outside the code list | [CC BY 4.0](LICENSE). Credit the creator, link to the source and license, preserve applicable notices, and indicate changes. Commercial reuse and resale are allowed. Avoid implying endorsement or imposing additional restrictions on the licensed material. |
| Scripts, tests, developer tools, HTML templates including embedded CSS and JavaScript, GitHub workflows and requirements.txt | [MIT](LICENSE-MIT). Keep the copyright and permission notice with copies or substantial portions of the software. The HTML templates carry the notice into generated previews. |
| A copy of the entire skill | Keep both licenses and follow the terms for each part. Earlier releases retain their original terms. |

Example credit when adapting the guides

> Adapted from [Design Skill for Canva by tnkling](https://github.com/tnkling/design-skill-for-canva), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include revised workflow instructions.

The project license does not clear Canva library items, trademarks, photos, fonts, generated artwork or other third-party content. Check rights for the way you plan to distribute the product. Dependencies have their own licenses. See [rights and independence](DISCLAIMER.md), the [CC legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en) and [MIT terms](https://opensource.org/license/mit).

[Privacy](PRIVACY.md) · [Security and private reports](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Change history](CHANGELOG.md)

[← Home](../README.md)

# Set up Design Skill for Canva

Pick one way to load the skill. You can try a brief without installing software or signing into Canva.

## Attach the chat instructions

1. [Download the TXT](https://github.com/tnkling/design-skill-for-canva/releases/latest/download/design-skill-for-canva.txt) or use `design-skill-for-canva.txt` from the extracted ZIP.
2. Attach it in a new private chat that can read text files.
3. Say “Follow the attached Design Skill for Canva for this conversation.”

If the chat cannot read the whole file, try a host with a larger context window or install the skill folder. Live Canva editing in Claude and Gemini has not been verified.

## Install in Codex

1. [Download the ZIP](https://github.com/tnkling/design-skill-for-canva/releases/latest/download/design-skill-for-canva.zip) and extract it once.
2. Move the folder containing `SKILL.md` into your skills directory. Create the directory if needed.
   - macOS and Linux — `~/.agents/skills/`
   - Windows — `%USERPROFILE%\.agents\skills\`
3. Start a fresh chat and use `$design-skill-for-canva`. If the skill is missing, restart Codex.

The path should end in `skills/design-skill-for-canva/SKILL.md`. Keep the accompanying folders together. If you use another skill host, follow its installation instructions. See the [Codex skills guide](https://developers.openai.com/codex/skills/).

## Check your setup

> Tell me which version of Design Skill for Canva you loaded. Can you control a browser, use the Canva connector, generate images or work with local files? Check without opening Canva or changing anything.

Available tools depend on your assistant. A listed tool does not confirm sign-in, workspace permissions or plan access. You can always ask for a layout plan or a critique of a redacted screenshot.

## Open Canva

Open [Canva](https://www.canva.com/) in the browser your assistant controls. Sign in privately and select the intended team. If the assistant uses a separate browser, complete sign-in there when prompted. Never paste passwords, cookies or security codes into chat.

If you changed assistants or started a new chat, bring over your brief and chosen direction. For the [museum invitation](../README.md#try-a-brief), try this next.

> Build the invitation in a new private Canva design. Use fictional details. Make the date, time and location separately editable. Check a longer location at phone size. Give me the owner link and tell me what you tested. Keep it private.

Open the saved design and select a text field. If the entire image moves, ask the assistant to rebuild the wording as native text. For Etsy templates, [test the buyer experience](examples.md#test-the-buyer-experience) before promising Free compatibility.

### About the connector

Your host may also offer the [official Canva connector](https://www.canva.dev/docs/apps/mcp/). Review its requested permissions. It can help with supported actions such as finding a design or exporting a file. Browser control is separate. The skill skips whole-design AI generation unless you request it. See [Canva's MCP usage policy](https://www.canva.dev/docs/apps/mcp/usage-policy/).

## Troubleshooting

- **I only got a plan.** Check browser access. A link alone cannot grant editor control. In chat alone, ask for a layer-by-layer guide to follow yourself.
- **The wrong account opened.** Stop editing and confirm the team, design title and page.
- **An upload timed out.** Check Uploads or Projects before retrying. See [recovery steps](../references/troubleshooting.md).
- **Canva asks me to pay.** Skip payment, identify the premium item or action and ask for a replacement. Retest on the intended buyer plan.
- **A guide is missing.** Check for a nested folder after extracting the ZIP. Replace the complete folder if files are missing.

## Update or remove

Keep one active copy. Back up customizations outside the skills directory, then replace the complete folder in its existing location. For a clean Git clone, run `git pull --ff-only` in the clone. Replace the old `$canva-designer` command in saved prompts.

To uninstall, move the folder outside the skills directory. Disconnect the Canva integration separately if desired. Your designs and private working files stay in their original locations.

For a local installation, run the [offline package check](tools.md#check-the-installation) if a guide or script is missing.

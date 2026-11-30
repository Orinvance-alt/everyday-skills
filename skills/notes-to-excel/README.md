# Add up a few expenses

Paste a few expense notes into Claude and ask for an Excel file. You get a table you can edit, with a total that updates when you change an amount.

[Download the sample Excel file](example.xlsx?raw=true) · [Open the request to copy](try-this.txt)

## What you need

Use **Claude.ai** with file creation enabled. Sonnet 5.5 and Opus 5.5 are model options if your plan offers them. This example uses Claude's built-in **xlsx Skill**, which helps it make spreadsheet files. You don't need to install a separate Skill.

## Try it

1. In Claude, open **Settings → Capabilities** and turn on **Create and edit files**. Some accounts show the older name, **Code execution and file creation**.
2. Start a new chat. Copy the text below, including the three expenses, and send it.
3. Download the Excel file Claude gives you. Open it and check the amounts.

```text
Make an Excel file from these expenses in USD.
Use the xlsx skill. Put the item names and amounts in separate columns.
Add a total that updates if I change an amount.

Coffee 4.50
Lunch 12.00
Bus 2.75
```

The total should be **$19.25**. Change Lunch from **12.00** to **15.00**; the total should become **$22.25**. If it stays the same, ask Claude to use a formula for the total.

Use made-up expenses for your first try. Leave out private payment or account details.

The download is a worked example with sample data, not a recorded Claude run. Your file may look different. The example's total formula was checked, including the change above.

## Sources

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Claude model availability](https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans)
- [Anthropic's xlsx Skill](https://github.com/anthropics/skills/tree/main/skills/xlsx)

Checked November 30, 2026. Model access and setting names can change.

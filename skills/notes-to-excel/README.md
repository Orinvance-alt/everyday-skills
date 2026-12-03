# Add up a few expenses

Ask Claude to turn three lines of expense notes into an Excel file. You'll get a table you can edit, with a total that updates when you change an amount.

New to Claude Skills? [Make your first Excel file without writing code](first-skill.md)

- [Download the sample Excel file](example.xlsx?raw=true)
- [Open the request to copy](try-this.txt)

## What you need

Open [Claude.ai](https://claude.ai) in your browser, and use Excel to open the file you download. Sonnet 5.5 and Opus 5.5 are model options if your plan offers them.

This uses Anthropic's built-in xlsx Skill, which helps Claude make Excel files. A Skill is a set of instructions for a task. You don't need to install this one yourself.

## Try it

1. In Claude, open Settings, then Capabilities. Check that Create and edit files is on. Some accounts call it Code execution and file creation.
2. Start a new chat. Copy and send the whole request below, including the three expenses.
3. When Claude gives you an Excel file, download it and open it in Excel.

On Team or Enterprise accounts, an organization owner may need to enable file creation.

```text
Make an Excel file from these expenses in USD.
Use the xlsx skill. Put the item names and amounts in separate columns.
Add a total that updates if I change an amount.

Coffee 4.50
Lunch 12.00
Bus 2.75
```

## Check the total

The total should be $19.25. Change the Lunch amount from 12.00 to 15.00. The total should become $22.25.

A formula is a calculation saved in a spreadsheet cell. It lets the total update when you change an amount. If the total stays the same, ask Claude: "Please use an Excel formula for the total so it updates when I change an amount."

Use the made-up expenses above for your first try. Leave out private payment or account details.

The sample file was made for this guide, and its total formula was checked, including the change above. It isn't from a recorded Claude chat. Your file may look different.

## Sources

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Claude model availability](https://support.claude.com/en/articles/8606394-how-large-is-the-context-window-on-paid-claude-plans)
- [Anthropic's xlsx Skill](https://github.com/anthropics/skills/tree/main/skills/xlsx)

Checked November 30, 2026. Model access and setting names can change.

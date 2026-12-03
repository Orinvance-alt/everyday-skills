# Make your first Excel file in Claude

By [Orin Vance](https://x.com/OrinVance)

Try your first Claude Skill by asking for a small Excel file. You'll use the built-in `xlsx` Skill in Claude.ai. A Skill is a set of task instructions Claude can load.

This exercise is for the Claude.ai website. It uses a built-in file Skill, with no separate Skill download or code for you to write.

## Start in Claude.ai

Sign in to [Claude.ai](https://claude.ai) in a browser. Open Settings > Capabilities and check that **Create and edit files** is on. Some layouts call it **Code execution and file creation**.

That setting lets Claude make files in the chat. You can still type your request in ordinary English.

Anthropic says built-in document Skills are used automatically when relevant. You don't need to upload a Skill ZIP for this exercise. If your account also lists the Excel Skill under Customize > Skills, check that it is enabled.

## Make one small file

Start a new chat. Copy and send the complete request below, also saved in [first-try.txt](first-try.txt).

```text
Make a downloadable Excel (.xlsx) file from these made-up expenses in USD.
Put the item names and amounts in separate columns.
Add a total with a formula so it updates when I change an amount.

Coffee 4.50
Lunch 12.00
Bus 2.75
```

Here, a formula means a calculation saved inside a spreadsheet cell.

Look for a file ending in `.xlsx` that you can download. That's an Excel workbook. If the reply only contains a table in the chat, ask:

> Please attach an Excel .xlsx file I can download.

Download the file and open it in Excel or another spreadsheet app that recalculates Excel formulas.

## Check it before using your own data

The file should contain Coffee 4.50, Lunch 12.00, and Bus 2.75, with a total of **19.25 USD**.

Change the Lunch amount from 12.00 to 15.00. The total should become **22.25 USD**. This checks that the total is a working calculation rather than a fixed number. Put Lunch back to 12.00 when finished.

If the total stays at 19.25, ask Claude:

> Please make the total use an Excel formula so it updates when I change an amount.

Start with these made-up expenses. You don't need to upload a real receipt or share payment details.

![Documented Claude.ai setup and a small expense exercise. The local reference total is 19.25 USD; changing Lunch from 12.00 to 15.00 should give 22.25 USD.](first-skill.png)

## A reference you can open

[Download our existing practice workbook](https://raw.githubusercontent.com/Orinvance-alt/everyday-skills/main/skills/notes-to-excel/example.xlsx). It uses the same fictional expenses and was made locally for the original [expense lesson](https://github.com/Orinvance-alt/everyday-skills/tree/main/skills/notes-to-excel).

The reference is not a Claude chat result. This round checked its stored inputs, total formula, and saved total against the published file. The amount-change check above also has an independent arithmetic answer. We have not run this request in Claude.

## Account and model conditions

Anthropic's current user help lists file creation and Skills for Free, Pro, Max, Ultra, Team, and Enterprise accounts. Normal usage limits apply. A Team or Enterprise owner may control whether these features are available.

Those user-help pages do not give an `xlsx`-specific model/version list. This guide does not certify a named model. Use the file-creation options available in your account; if the controls are missing, check the current help or your organization's settings before continuing.

The setup path here comes from official documentation, not a live screenshot of your account. This exercise doesn't cover custom Skill installation, Claude Code, the API, or other chat apps.

## Sources

Checked December 2, 2026, Pacific time.

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Anthropic's xlsx Skill](https://github.com/anthropics/skills/blob/main/skills/xlsx/SKILL.md)


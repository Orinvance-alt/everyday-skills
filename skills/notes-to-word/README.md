# Turn notes into a Word checklist with Claude

By [Orin Vance](https://x.com/OrinVance)

Turn a few lines of notes into a Word file you can edit. This exercise uses Anthropic's built-in `docx` Skill in the Claude website. A Skill is a set of task instructions Claude can load; `docx` is the Word document Skill.

One note in this exercise has no date. Leave it that way so you can check whether the file preserves what you actually wrote.

## Start in Claude

Sign in to [Claude](https://claude.ai) in your browser. Open Settings > Capabilities and check that **Create and edit files** is on. Some layouts call it **Code execution and file creation**.

Anthropic says its built-in document Skills are used automatically for relevant tasks when file creation is enabled. You do not need to download a Skill ZIP or write code for this exercise. If your account lists the Word Skill in Customize > Skills, check that it is enabled.

## Ask for one file

Start a new chat. Copy and send the whole request below, also saved in [try-this.txt](try-this.txt).

```text
Make a downloadable Word (.docx) checklist from these made-up notes.
Use a table with Done, Task, and When columns. Leave Done cells empty so I can type an x when I finish a task.
Keep each task and its timing as written. If no timing is given, write Not set in When.
Do not add tasks or invent dates.

Notes
Buy coffee filters - Saturday
Water the plants - Sunday morning
Return the library book
Check the bike tires - before the next ride
```

Look for a downloadable file ending in `.docx`. That is a Word document. If Claude only writes a table in the chat, ask:

> Please attach a Word .docx file I can download and edit.

Download it and open it in Word or another app that can edit Word files. The Done column uses ordinary editable cells. Type x in a cell when you finish a task.

## Compare the file with your notes

There should be four tasks, with these exact task and timing pairs. The Done cells should be empty.

| Task | When |
| --- | --- |
| Buy coffee filters | Saturday |
| Water the plants | Sunday morning |
| Return the library book | Not set |
| Check the bike tires | before the next ride |

No calendar dates were supplied. Saturday should still say Saturday, and the library-book task should say Not set. The bike task also has a condition, not a calendar deadline.

Type an x in one Done cell and save the file. This checks that you can edit the checklist. If a task is missing or a date has been added, compare the file with the original notes and ask Claude to correct that specific row before using it.

You can copy the [expected result](expected-result.txt) as a reference. The image below illustrates that same expected result. Neither is a recorded Claude output; this request has not been run in Claude.

![Four made-up notes beside an expected Word checklist. All four tasks are preserved. Return the library book has Not set in When, because the note had no timing. The Done cells are empty.](notes-to-word.png)

## Account and model conditions

This lesson covers the Claude website and its built-in Word Skill. It does not cover custom Skill installation, Claude Code, or other chat apps.

Anthropic's current help lists Skills and file creation for Free, Pro, Max, Ultra, Team, and Enterprise accounts. Your usual usage limits apply. A Team or Enterprise owner can control access to these features. You also need an app that can edit `.docx` files; its own account or license conditions may apply.

The help pages below do not publish a `docx`-specific model/version list. This guide has not tested a named model. If file creation is unavailable in your chat, check the current help and your account or organization controls.

The setting names here come from official documentation. They are not screenshots of your account. Start with the made-up notes rather than personal reminders or private work details.

## Sources

Checked December 2, 2026, Pacific time.

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Anthropic's docx Skill](https://github.com/anthropics/skills/blob/main/skills/docx/SKILL.md)

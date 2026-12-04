# Turn event notes into a PowerPoint with Claude

By [Orin Vance](https://x.com/OrinVance)

Make four editable slides for a small event. You'll use Claude's built-in `pptx` Skill, which helps it create PowerPoint files. A Skill is a set of task instructions Claude can load.

The practice notes describe a fictional book swap. They include a date and a place but leave out the start time. That gives you something specific to check in the download.

## Start in Claude

Sign in to [Claude.ai](https://claude.ai) in a browser. Open Settings > Capabilities and check that **Code execution and file creation** is on. Some layouts call it **Create and edit files**.

Anthropic says its built-in PowerPoint Skill is used automatically for relevant tasks when file creation is enabled. You do not need a separate Skill download or code for this exercise. If your account lists the PowerPoint Skill in Customize > Skills, check that it is enabled.

## Ask for four slides

Start a new chat. Copy and send this whole request, also saved in [try-this.txt](try-this.txt).

```text
Make a downloadable PowerPoint (.pptx) from these fictional event notes.
Use exactly four slides, including the cover:
1. Neighborhood book swap
2. When and where
3. What to bring
4. How it works

Use editable text and shapes, not pictures of text.
On the When and where slide, include Date, Place, and Start time. No start time is supplied, so write Not set.
Keep the supplied details. Do not add a street address, registration link, or cost.
Save it as book-swap.pptx.

Notes
Event: Neighborhood book swap
Date: December 12, 2026
Place: Community room
Bring: Up to 3 books you no longer need
Plan: Put books on tables and choose something to take home
```

The notes are also available in [event-notes.txt](event-notes.txt).

Look for a file ending in `.pptx`. That's a PowerPoint presentation. If the reply only gives you an outline in the chat, ask:

> Please attach a PowerPoint .pptx file I can download and edit.

Download it and open it in PowerPoint or another app that can edit `.pptx` files.

## Check the download

There should be exactly four slides, including the cover. Check the details against your notes:

| Detail | What should appear |
| --- | --- |
| Event | Neighborhood book swap |
| Date | December 12, 2026 |
| Place | Community room |
| Start time | Not set |
| What to bring | Up to 3 books you no longer need |
| Plan | Put books on tables and choose something to take home |

Click the title on one slide and change a word. Save the file, close it, and reopen it to check that your change remains. If the whole slide selects as one picture, ask Claude to recreate it with editable text and shapes.

If it adds a time or changes the place, point out that specific detail and ask for a corrected file. Check each corrected slide again. View the deck in slideshow mode too; some problems only become obvious at full size.

## A reference file to compare

[Download the local reference PowerPoint](book-swap-reference.pptx?raw=true). It uses the same notes and four-slide outline. Your file can look different while preserving the same information.

The reference was made locally with ordinary presentation tools. Its slide count, text and editable objects were checked, and every slide was rendered for visual review. We have not run this request in Claude. The reference and the four pictures below are not evidence of a particular model's output.

Each picture shows a complete slide from the reference file, with a short reminder around it.

![Cover of the fictional book swap presentation, made locally.](notes-to-powerpoint.png)

![The date and place stay as supplied. The missing start time says Not set.](notes-to-powerpoint-02.png)

![What to bring stays Up to 3 books you no longer need.](notes-to-powerpoint-03.png)

![The two activity steps stay in order. Try editing a title and saving the file.](notes-to-powerpoint-04.png)

## Account and model conditions

This lesson covers Claude.ai on the web and its built-in PowerPoint Skill. Anthropic's current help lists Skills and file creation for Free, Pro, Max, Ultra, Team, and Enterprise accounts. Your normal usage limits apply. Team or Enterprise settings may be controlled by an owner.

The help pages do not give a `pptx`-specific model/version list. We have not tested a named model or checked a logged-in Claude account for this lesson. Use the file-creation options available in your account; check the current help or your organization's settings if the controls are missing.

You also need an app that can edit PowerPoint files. Its own account or license conditions may apply. This exercise does not cover Claude's separate Slides template, Claude Code, the API, or third-party chat apps.

## Sources

Checked December 3, 2026, Pacific time. This is an existing Skill, not a new-release announcement. The latest commit to the Skill file returned by GitHub when checked was November 16, 2026; it describes packaging and validation fixes, not the original launch of PowerPoint creation.

- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)
- [Anthropic's pptx Skill at the reviewed revision](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pptx/SKILL.md)

More examples are in [everyday-skills](https://github.com/Orinvance-alt/everyday-skills). Find Orin on [X](https://x.com/OrinVance) or [Reddit](https://www.reddit.com/user/OrinVance/).

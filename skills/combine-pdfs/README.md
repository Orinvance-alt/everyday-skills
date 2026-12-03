# Combine two PDFs with Claude

By [Orin Vance](https://x.com/OrinVance)

Put a trip plan and a packing list into one file you can send together. This lesson uses Anthropic's built-in `pdf` Skill.

## Try it

You need Claude.ai with file creation enabled. In Settings > Capabilities, look for **Code execution and file creation**, or **Create and edit files** in the newer layout. Anthropic's PDF Skill is built in and is used when relevant.

1. Download [trip-plan.pdf](trip-plan.pdf) and [packing-list.pdf](packing-list.pdf). The trip plan has 2 pages; the packing list has 1.
2. Start a chat in Claude.ai, attach both files, and paste this request. It is also saved in [try-this.txt](try-this.txt).

```text
Combine the uploaded PDFs in this order:
1. trip-plan.pdf
2. packing-list.pdf

Keep every page in its original order and layout. Don't rewrite the text or add a cover page.

Call the result weekend-pack.pdf. Tell me how many pages each input has and how many pages are in the result.
```

3. Download the result and open it. Check the pages yourself.

## Check the download

The result should have **3 pages**, in this order:

1. Weekend plan: Saturday
2. Weekend plan: Sunday
3. Packing list

A correct page count can still hide a repeated or missing page. Compare each page with the originals, including the small text. Keep the original files.

[weekend-pack-example.pdf](weekend-pack-example.pdf) is a reference made locally with Python. Its page text, order, and rendered appearance were checked against the inputs. It was not produced in Claude.

![Two PDFs with 2 and 1 pages become one 3-page file. Compare the page order and contents. Local file example.](combine-pdfs-example.png)

## Account and model conditions

Anthropic's current help pages list file creation and Skills for Free, Pro, Max, Ultra, Team, and Enterprise accounts. Normal usage limits apply. Team and Enterprise settings may be controlled by an owner.

The help pages do not name a minimum model version for this PDF workflow. No named Claude model was tested for this lesson. The web chat route above is the documented route we explain; Claude Code, API, and other chat apps were not tested.

Start with the ordinary, unsigned practice PDFs here. Signed or password-protected documents need separate handling.

## About the files

All sample content is fictional. The files and picture were made locally with ordinary PDF and image tools. The picture shows real sample pages, without a simulated Claude interface.

These are practice files and a request you can copy, not a new Skill package. The Skill is provided by Anthropic.

## Sources

Checked December 2, 2026, Pacific time. This is an existing Skill, not a new-release announcement.

- [Anthropic's pdf Skill instructions](https://github.com/anthropics/skills/blob/2c5958ecac7cee2b583967a2c4981d0f4a75c579/skills/pdf/SKILL.md). The latest file commit returned by GitHub when checked was November 6, 2026.
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude)

More examples: [everyday-skills](https://github.com/Orinvance-alt/everyday-skills). You can find Orin on [X](https://x.com/OrinVance) and [Reddit](https://www.reddit.com/user/OrinVance/).

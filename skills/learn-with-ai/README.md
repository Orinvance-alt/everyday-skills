# Learn how discounts work with the socratic-tutor Skill

By [Orin Vance (@OrinVance on X)](https://x.com/OrinVance)

Use Jane Street's socratic-tutor as an AI tutor that asks one question at a time. This beginner lesson uses shopping discounts you can check yourself.

The Skill is a set of teaching instructions published by Jane Street. It is designed to check your starting point, ask questions, and revisit things you have trouble with. The exercise below is our own worked example.

## What you need

Use a regular text chat in an AI app you already have access to. The author's README describes a paste-in method for plain chatbots, so this first try needs no terminal, connector, API key, or Skill installation.

| Item | What applies here |
| --- | --- |
| Skill | Jane Street's socratic-tutor, a real SKILL.md package |
| Method in this guide | Paste its instructions into one chat. This does not install the Skill in your app. |
| Model and version | The author does not list a model/version compatibility table. This guide has not verified named models. |
| Account and cost | Use an existing chatbot account. The instructions are MIT licensed; your AI app's usual fees and usage limits still apply. |
| Permissions | This exercise only needs text. Use the fictional prices below; no shopping account, private files, or payment access is needed. |

## Start a small lesson

1. Open the [original Skill instructions](https://github.com/janestreet/agent_skills/blob/7c6715c29548a3b39d4a9545c698ee4fd17a7213/socratic-tutor/SKILL.md). Read through them. Copy from the Socratic Tutor heading down to the end. Skip the small name and description block at the top. The file's Raw view shows plain text you can copy.
2. Open a fresh text chat in your AI app.
3. Paste the instruction body, then add this request underneath it in the same message.

```text
Use the Socratic Tutor instructions above to teach me how discounts work, starting with the basics.
Start by checking what I already know, one question at a time. Wait for my answer.
Focus on finding a percentage of a price, working out a sale price, and applying two discounts in a row.
Use small dollar amounts. I want to solve a new problem without help.
```

The same request is in [try-this.txt](try-this.txt).

4. Answer the first question before moving on. The source instructions call for a short starting check, with questions sent separately, followed by a progress map. The wording will vary.
5. After practicing, try a new problem from [practice.txt](practice.txt) without reading the answers first. Say how you worked it out. Check against [the answer key](answer-key.md).

## A result you can check

Two separate 20% discounts on $100 give:

| Step | Price |
| --- | --- |
| Starting price | $100 |
| After the first discount | $80 |
| After the second discount | $64 |

The second discount is 20% of $80, which is $16. The final price is $64 and the overall saving is 36%.

If you answered $60, check the starting amount for the second discount. This gives you a specific place to investigate instead of relying on the tutor's praise or confidence.

![Worked discount example](discount-example.png)

## Check the tutor as well

Watch whether it pauses for your answer. If it sends a question and its answer together, ask it to pause after the next question.

If it accepts a wrong number, compare the calculation with the answer key and ask it to check the current price at each step. Correcting the tutor is useful here; trusting its score is not a substitute for checking the math.

After a correct answer, try a different price or a different rate without a hint. Repeating the example above would only show that you remember that example. The Skill's own rules require more than one check before increasing a level.

If you only want an answer, say so. This Skill is designed for a continuing lesson and can feel slow when you just need a number.

## Stop and come back later

The source includes these chat commands:

- show progress displays the current learning map
- easier asks for a lower difficulty
- just tell me requests a direct answer for the current question
- save state asks for a compact session summary

To continue in a new chat, first paste the original instructions again, then type resume from: and paste the saved summary. This is a manual handoff. It does not promise automatic memory between chats.

## Installing it later

The author's other route is to copy the skill folder into a coding agent that supports SKILL.md. Setup depends on that app, so this guide keeps the first try in a normal chat.

For Claude's separate installed-Skill route, its [current help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude) describes ZIP upload under Customize > Skills and requires code execution/file creation to be enabled. That is a different setup from pasting text. We have not tested that upload with this Skill.

## Source and checks

Jane Street added the Skill on November 3, 2026 in [commit 7c6715c](https://github.com/janestreet/agent_skills/commit/7c6715c29548a3b39d4a9545c698ee4fd17a7213). This guide links to that fixed revision so you can see the instructions it describes. A later update elsewhere in the repository does not mean this Skill has a new release.

- [Author's current README and usage methods](https://github.com/janestreet/agent_skills/blob/master/README.md)
- [Reviewed Skill file](https://github.com/janestreet/agent_skills/blob/7c6715c29548a3b39d4a9545c698ee4fd17a7213/socratic-tutor/SKILL.md)
- [Author's MIT license](https://github.com/janestreet/agent_skills/blob/master/LICENSE.md)

The author's README and Skill instructions were checked again on December 2, 2026. The arithmetic and files in this lesson were checked locally. A full tutoring session, app setup, and named-model compatibility have not been tested for this guide. The graphic is ordinary text and diagram layout, not a chatbot screenshot.

[Orin Vance on X](https://x.com/OrinVance) | [Reddit](https://www.reddit.com/user/OrinVance/) | [More examples on GitHub](https://github.com/Orinvance-alt/everyday-skills)

# Make a draft less like an ad

Use Humanizer to make a short draft sound less like an ad. Then compare it with the original to check that the facts stayed the same.

Humanizer is an editing Skill by blader. A Skill is a saved set of instructions for an AI assistant. You add this one to Codex; it isn't built in by OpenAI. This guide uses version 3.1.0, released on September 28, 2026.

## What you need

Use Codex on your computer, with Skills available and access to a model through your account. You don't need to write code for this example.

Humanizer 3.1.0 does not name a required model or minimum model version. That does not mean every model gives the same edit. This lesson covers Codex; the author's other client instructions are linked below but were not tested here.

The Skill is MIT-licensed. Your Codex plan allowance or API billing still applies; installing it does not give you extra model access. See the [current OpenAI pricing and access conditions](https://learn.chatgpt.com/docs/pricing).

## Add the Skill once

If Humanizer 3.1.0 is already available in your Skills list, skip this step.

In Codex, paste this request and review its installation details before proceeding:

```text
$skill-installer Install Humanizer from https://github.com/blader/humanizer/tree/v3.1.0. Keep version 3.1.0 and use humanizer as the skill name.
```

The link above points to version 3.1.0. In a new message, ask Codex to confirm that this version is available before trying the example. If the installer or Skill isn't available, follow the [official Skills setup instructions](https://learn.chatgpt.com/docs/build-skills).

## Try a small draft

Open [the copyable request](try-this.txt), paste it into a Codex message, and send it. The `$humanizer` at the start names the Skill; it is not a command to run in a terminal. The request asks it to keep the facts.

The practice draft is fictional:

> We're excited to share our new note template! It's not just a template; it's a whole new way to stay organized. It has three sections: tasks, owners, and due dates.

After editing:

> Our new note template has three sections: tasks, owners, and due dates.

This example was edited in an Orin Vance Codex chat using the installed Humanizer 3.1.0 instructions. It hasn't been tested with other models or AI detectors. Your wording may differ.

Download [the original](before.txt) and [the edited version](after.txt) if you want to compare them side by side.

## Check the edit

The template is still new. It still has exactly three sections: tasks, owners, and due dates. No extra benefit, date, or usage claim was added. The excited opening and vague promise were removed.

Check names, numbers, dates, links, and any limitations in your own draft. Reject a rewrite that changes them. Keep a copy of the original.

You still need to check that your claims are true. Humanizer edits wording and doesn't guarantee an AI-detector result.

## Sources

Checked December 1, 2026:

- [Humanizer 3.1.0 release](https://github.com/blader/humanizer/releases/tag/v3.1.0)
- [Author's versioned README](https://github.com/blader/humanizer/blob/v3.1.0/README.md)
- [Humanizer 3.1.0 instructions](https://github.com/blader/humanizer/blob/v3.1.0/SKILL.md)
- [OpenAI: build and use Skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI: pricing and access](https://learn.chatgpt.com/docs/pricing)

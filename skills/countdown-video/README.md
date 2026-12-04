# Make a countdown video in Codex with Remotion

By Orin Vance

Make a short clip that counts from 5 to 1, then says Go. The numbers stay on screen for one second each. Go stays for one more second, so the whole file is six seconds long.

Remotion's Agent Skills give a coding assistant instructions for building videos. Remotion renders the project into a playable file. You can describe the clip in ordinary English, but this needs local setup on a computer.

## What this example shows

This example was made in a Codex desktop chat using the installed Remotion Skills. Both MP4 files were rendered locally with Remotion 4.0.548. The second export changes the ring from orange to teal.

[Download the orange clip](countdown-orange.mp4) or [the teal version](countdown-teal.mp4). These are actual six-second exports, not screenshots of a proposed video. Both are silent.

![The same moment in two exported countdown clips. The number, position and background match; the ring changes from orange to teal.](color-comparison.png)

The two versions have the same 1080 × 1080 size, 30 frames per second and 180-frame duration. I checked the first and last frames and both sides of each number change. The ending is complete in both files. That checks this small example; it doesn't establish how the Skill handles footage, captions or longer videos.

## Before you start

- Use Codex on a computer with access to a coding model and permission to work in a project folder. Your normal Codex plan or usage charges apply. This example doesn't require a separate video-generation API.
- Install a current Node.js version that the project supports. This copy was run with Node.js 24.14.0. Its package file also supports Node 20.19+ and 22.13+ within those major versions.
- Add Remotion's official Agent Skills to your coding assistant. If they are already installed, use them rather than installing another copy. The [official setup page](https://www.remotion.dev/docs/agents/skills) lists the current installation options.
- Remotion is free for individuals and companies of up to three people under its current terms. Other organizations need the appropriate license. Check [Remotion's license page](https://www.remotion.dev/docs/license/pricing) for your situation.

The official Skill instructions support several coding assistants. This example was run in Codex. No particular model version is required by this tutorial, and I haven't compared the result across models. A plain chatbot without access to a project folder and local tools cannot run these steps by itself.

## Try it

Open a new, empty project folder in Codex. Paste the first request from [try-this.txt](try-this.txt). It asks for the dimensions, exact timing and an MP4 export.

Let Codex create the Remotion project and install its project dependencies. The first render may also download Remotion's rendering browser. Preview the clip before exporting. You should see 5, 4, 3, 2, 1, then Go, with no missing number or blank ending.

For a starting point that already runs, download [countdown-project.zip](countdown-project.zip), extract it, and open the extracted folder in Codex. Ask Codex to install the locked dependencies with `npm ci` and run `npm run dev`. This sample is built with Remotion and is subject to [Remotion's license](https://www.remotion.dev/docs/license/pricing). The editable files are in `src`.

## Make one change and check it

Ask for only the ring color to change. Keep the numbers, layout, background and timing fixed. Export a second file instead of overwriting the first one.

Open both videos. Check each number lasts a second and Go is still visible at the end. If a number disappears or the duration changes, ask Codex to fix that specific problem before adding music or other effects.

In this project, the ring color is a separate input. The teal export uses `teal-props.json`; the animation code is shared. Keeping that change separate makes it easier to check what changed.

## Sources and scope

Checked December 4, 2026. This is an example using an existing Skill, not a new Skill announcement.

- [Remotion Agent Skills](https://www.remotion.dev/docs/agents/skills)
- [Create a Remotion project](https://www.remotion.dev/docs)
- [Rendering a video](https://www.remotion.dev/docs/cli/render)
- [License and pricing](https://www.remotion.dev/docs/license/pricing)

The clip is AI-assisted code rendered into motion graphics. It uses text and simple shapes, with no generated footage, voice, music or third-party media. The MP4 retains Remotion's normal encoder comment. The model name used by this chat wasn't recorded, so this is not a model comparison.

[Orin Vance on X](https://x.com/OrinVance)

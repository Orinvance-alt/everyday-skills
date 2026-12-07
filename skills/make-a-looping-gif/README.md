# Turn a still image into a looping GIF with slack-gif-creator

By [Orin Vance](https://x.com/OrinVance)

Give a still image a small movement that repeats. This example uses the mug cutout from the [background removal lesson](../remove-photo-background), so you can follow it without making another image.

![A white coffee mug gently wobbles on a dark blue circle over a cream background](mug-loop.gif)

## What you need

This walkthrough was run in Codex desktop with the installed slack-gif-creator Skill and local Python. The Skill comes from Anthropic's example collection. It provides instructions and Python utilities for making GIFs; the animation here uses its GIFBuilder.

You need Codex access, permission to install the Skill, and a working Python environment with Pillow, ImageIO and NumPy. Your normal Codex access and usage limits apply. The animation is rendered locally and does not use an extra image or video generation API.

The Skill does not specify a required chat-model version. We did not compare models or run this example in Claude.ai or Claude Code.

## Try it in Codex

1. Ask the Skill Installer to add the official Skill and check its dependencies in an isolated environment.

~~~text
Use $skill-installer to install skills/slack-gif-creator from the anthropics/skills GitHub repository. Check Pillow, ImageIO and NumPy in an isolated Python environment. Keep my other projects unchanged.
~~~

Confirm that Codex can find slack-gif-creator before continuing. OpenAI documents automatic detection of newly installed skills; its guide recommends restarting Codex if a Skill does not appear.

2. Download [the transparent mug PNG](../remove-photo-background/mug-cutout.png) and attach it to the chat, or give Codex access to that file in your project. Keep the original.

3. Copy this request. You can also download it as [request.txt](request.txt).

~~~text
Use slack-gif-creator to turn this transparent PNG into a 600 by 600 GIF. Give it a gentle side-to-side wobble lasting 2.4 seconds and make it repeat forever. Keep the whole existing cutout inside the frame. Use a solid background and keep the photo itself unchanged. Show the saved file size and check the frame timings before handing it back.
~~~

4. Download the GIF and watch two full loops. Look for a sudden jump where it starts again. Check that the cup stays inside the frame and the text is readable at the size you will share.

## What was checked

The [actual GIF](mug-loop.gif) is 600 by 600 pixels, has 48 frames at 50 milliseconds each, and repeats indefinitely. Adding the frame delays gives 2.4 seconds. Its size is 2,493,746 bytes, about 2.5 MB.

We checked the decoded frames, the transition from the last frame back to the first, and the visible subject bounds. The animation moves the existing cutout with Python; it does not redraw the cup with a model. The source already crops part of the rim and handle, and that source framing remains.

The warm background is part of this GIF. The earlier PNG is the transparent source. GIF's limited color palette can add grain or reduce subtle photo colors.

X supports looping GIFs. Its help page currently lists a 5 MB limit on mobile and 15 MB on the web, and allows one GIF per post. Platform playback still needs checking after upload.

## Reuse the exact example

[make_mug_gif.py](make_mug_gif.py) contains the small animation script. [requirements.txt](requirements.txt) lists the package versions used in this run. Give those files and the PNG to Codex, then ask it to run the script with the installed slack-gif-creator folder in an isolated Python environment.

This sample is set up for the supplied mug. If you replace the photo, update its credit too. The tested runtime was Python 3.12.16, Pillow 13.0.0, ImageIO 2.38.2 and NumPy 2.3.5.

## Sources and image credit

- [Anthropic's slack-gif-creator](https://github.com/anthropics/skills/tree/b9e19e6f44773509fbdd7001d77ff41a49a486c1/skills/slack-gif-creator), an Apache-2.0 example Skill. Its utility is used by the script and is not copied into this lesson.
- [OpenAI's Skill installation guide](https://learn.chatgpt.com/docs/build-skills#install-curated-skills-for-local-use).
- [X photo and GIF guidance](https://help.x.com/en/using-x/posting-gifs-and-pictures).
- [Coffee in a mug by Kurt Kaiser](https://commons.wikimedia.org/wiki/File:Coffee_in_a_mug.jpg), CC0. The source photo was edited with AI to remove its background in the earlier lesson. This GIF adds an AI-assisted Python animation and ordinary text and shapes.

Sources checked December 6, 2026. This is a use example of an existing Skill, not a release announcement.

# Remove a photo background in Codex with imagegen

By [Orin Vance](https://x.com/OrinVance)

Turn a mug photo into a transparent PNG, then check the open space inside its handle. A transparent PNG lets you place the mug on another background.

![The source photo and the actual imagegen cutout, shown on dark and light backgrounds](comparison.png)

## What you need

Use a Codex chat that provides the imagegen Skill and the built-in image generation tool. imagegen is OpenAI's guidance for creating and editing images. The Skill needs that image tool to do this task.

Tool access and usage limits depend on your Codex client and account. This example used the built-in tool in Codex desktop and did not use a separate API key. It does not establish access for every plan or client. The tool did not report an image-model version for this run. Other clients and model versions were not tested.

The Skill also documents a separate API/CLI route. That route requires an API key and its own billing. These steps use the built-in route.

## Try it

1. Download [the practice photo](mug-source.jpg), or use a photo you have permission to edit. Keep the original. Attach the photo to your Codex chat.
2. Ask Codex to use imagegen. You can copy this request.

~~~text
Use imagegen to remove the background from this photo and return a transparent PNG. Keep the visible mug, handle, coffee, color, and shape as close to the original as possible. Make the open space inside the handle transparent too. Keep the current framing and do not reconstruct cropped parts.
~~~

3. Save the returned PNG. PNG can store transparency. Saving a picture as PNG does not by itself remove a background.
4. Place the saved file over a dark background and a light one in an image or slide editor. Look inside the handle as well as around the outside of the mug. Compare the rim, coffee, reflections, and shape with the source.

If the background is still visible in a small area, try a focused follow-up.

~~~text
Keep the mug and coffee unchanged. Remove only the remaining specks inside the handle and just outside the mug. Keep those areas transparent.
~~~

If your chat cannot edit images, check its available tools before continuing. Repeating the request will not add a missing tool.

## The result in this example

The shared [cutout PNG](mug-cutout.png) is the actual output selected from this run. The table and plate were removed, and the opening inside the handle is transparent. The comparison shows that same file on a dark background and enlarges the handle on white. The display backgrounds are separate from the downloadable cutout.

We checked the saved PNG's alpha channel, which stores transparency, and inspected it on both backgrounds. The small interior patch we sampled was transparent or nearly transparent. That spot check does not certify every edge pixel.

The source already cuts off part of the handle and rim. The request keeps that framing. Image generation can redraw details, so this is not a promise that every mug pixel stays unchanged. Keep the original for comparison, especially if the image will represent a real product.

[Copyable requests](request.txt) · [Source photo](mug-source.jpg) · [Actual cutout](mug-cutout.png) · [Comparison image](comparison.png)

## Sources

- [OpenAI imagegen Skill](https://github.com/openai/skills/blob/main/skills/.system/imagegen/SKILL.md). Official instructions checked December 6, 2026. This is a practical example, not a new-release announcement.
- [Coffee in a mug by Kurt Kaiser](https://commons.wikimedia.org/wiki/File:Coffee_in_a_mug.jpg), photographed July 15, 2017. Wikimedia Commons lists it under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). The practice file is the Commons 960-pixel preview.

The cutout was edited with the built-in AI image tool. The comparison uses the real source and output with ordinary vector layout. It is not an app screenshot.

More examples at [everyday-skills](https://github.com/Orinvance-alt/everyday-skills). [Orin Vance on X](https://x.com/OrinVance)

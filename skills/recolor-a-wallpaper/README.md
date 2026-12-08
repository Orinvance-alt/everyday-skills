# Make a phone wallpaper you can recolor

By [Orin Vance](https://x.com/OrinVance)

Make one pattern, then try different colors without starting over. This lesson uses Anthropic's **algorithmic-art** Skill, which guides Claude to create drawings with code and adjustable controls.

<img src="wallpaper-coral.png" width="200" alt="Dark blue phone wallpaper with curved coral and soft teal bands">
<img src="wallpaper-sand.png" width="200" alt="The same pattern with a sand background and terracotta and deeper teal bands">

## Try the example first

1. [Download wallpaper.html](https://github.com/Orinvance-alt/everyday-skills/raw/refs/heads/main/skills/recolor-a-wallpaper/wallpaper.html). Save it, then open it in a browser. GitHub's code preview does not run the editor.
2. Leave **Seed** at `42`, **Bands** at `11` and **Curve** at `110`.
3. Change a color under **Colors**. The pattern should stay in place.
4. Click **Download PNG**. The downloaded image should be **1080 × 2340** pixels. **Reset** restores the starting version.

<img src="viewer.png" width="700" alt="The actual local wallpaper editor with Seed, Bands, Curve and Colors controls on the left, the wallpaper on the right, and Download PNG below the controls">

The editor loads p5.js 1.7.0 from cdnjs and fonts from Google Fonts. It needs an internet connection to load those resources. It has no account sign-in or API key field and does not send your drawing to an AI service. If the drawing library is blocked, the page shows a loading error.

You can also download the finished [coral wallpaper](wallpaper-coral.png) or [sand wallpaper](wallpaper-sand.png). Your phone may crop the image to fit its screen.

## Make your own in Claude.ai

This route is for the **Claude.ai website**. It is not a Claude Code installation guide.

Turn on **Code execution and file creation** in Settings > Capabilities. In the updated settings layout it may be called **Create and edit files**. Then open [Customize > Skills](https://claude.ai/customize/skills).

If algorithmic-art is already listed, enable it. Otherwise:

1. Download [algorithmic-art.zip](https://github.com/Orinvance-alt/everyday-skills/raw/refs/heads/main/skills/recolor-a-wallpaper/algorithmic-art.zip).
2. In Customize > Skills, click **+**, then **+ Create skill** and **Upload a skill**.
3. Upload that ZIP and enable algorithmic-art. The archive contains the original Anthropic Skill files, not the wallpaper example.

Start a new chat and paste the [request](request.txt). Ask Claude for a downloadable HTML editor. Download its file and open it in your browser. A new generated editor may look different from this example.

As checked on December 7, 2026, Anthropic lists Skills for Free, Pro, Max, Ultra, Team and Enterprise accounts. Team or Enterprise policies can limit uploads or code execution. Normal account usage limits apply. This website route does not require a separate API key.

The Skill does not name a minimum Claude model version. Use a model and chat that support code execution on your account; a model name alone does not confirm that Skills are enabled.

## Check before keeping a version

- Change one color. The curves should stay in the same places.
- Click Next beside Seed. You should get a different pattern. Prev should return to the earlier pattern when the other settings stay the same.
- Keep the HTML file, seed, slider values and colors together. **A seed repeats a pattern inside the same drawing program. Seed 42 in a different generated file can produce a different result.**
- Check the PNG's dimensions, then preview it behind your phone's clock. If the top is too busy, ask for more empty space there. Don't fix that by stretching the exported image.

## What was checked

The example HTML was built in Codex after reading the official Skill and adapting its viewer template, then run in a local Chrome browser. Changing the palette preserved its geometry. The same settings and Reset reproduced identical PNG pixels. The seed controls, sliders and Download PNG were exercised; the download was 1080 × 2340. These are local example checks, not a Claude.ai model test or a guarantee about a newly generated file.

## Sources and reuse

The [original Skill](https://github.com/anthropics/skills/tree/b9e19e6f44773509fbdd7001d77ff41a49a486c1/skills/algorithmic-art) and viewer template come from Anthropic. The ZIP preserves its four source files from commit `b9e19e6f44773509fbdd7001d77ff41a49a486c1`, whose directory change is dated April 20, 2026. This lesson is a new example, not a new Skill release.

The template and packaged source use the included [Apache-2.0 license](LICENSE.txt). Orin Vance adapted the viewer's drawing, controls and accessibility details for this example. p5.js and Google Fonts remain separately hosted dependencies under their own terms.

Current account and upload conditions: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude). Sources checked December 7, 2026, America/Los_Angeles.

[X](https://x.com/OrinVance) · [Reddit](https://www.reddit.com/user/OrinVance/) · [More examples](../../README.md)

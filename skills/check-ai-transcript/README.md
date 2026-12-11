# Check an AI transcript before you use it

By Orin Vance

Before you turn a voice memo into a message or task list, replay the names, time and price. A small change in one of those details can change the task.

This is a short checking exercise. It is not an installable Skill or a model comparison.

![A practice recording and reference details to check](transcript-check.png)

## Try the practice recording

Download [the short WAV recording](practice-voice-memo.wav). It uses one computer-generated English voice, made locally with Windows text-to-speech.

Use a transcription feature you already have that accepts WAV files. Check that your app, model and plan support audio transcription; a text-only chat will not do this. Availability and charges depend on the tool you use. You do not need to install a Skill to do this exercise.

If your tool lets you give instructions, you can copy [this short request](request.txt):

```text
Transcribe the attached practice recording in English. Keep the names, quantities, time and price as spoken. Do not summarize or add a calendar date. Mark anything you cannot hear as [unclear].
```

Some transcription APIs do not accept a prompt. In that case, use the tool's transcription mode and do the checks below afterward.

## Listen and compare

Replay the recording while you read your transcript. Check these details:

| Detail | What the practice recording says |
| --- | --- |
| Names | Sam and Jamie |
| Quantity | Three notebooks |
| Price | Twelve dollars and fifty cents, or $12.50 |
| Time | Four thirty, or 4:30 |
| Day | Friday |

Writing `three` as `3`, or `four thirty` as `4:30`, keeps the meaning. A different number or name needs checking against the audio.

The recording does not give AM or PM, or a calendar date. Leave those unspecified. Do not fill them in when turning the transcript into a task list.

The full [reference text](reference-text.txt) comes from the script used to make this recording. It is not model output. Compare it after your first attempt.

## Check who is speaking, if needed

This practice clip has one voice. Sam and Jamie are mentioned in the words; they are not two speakers.

For a real conversation with several people, replay the changeovers and any overlap before using speaker labels. A label such as Speaker 1 does not tell you the person's name by itself. This single-voice exercise does not test speaker separation.

## What was checked here

The practice audio was created locally from the published script. Its WAV format, duration and non-silent audio data were checked. The image is ordinary editable vector layout using a waveform from that file and reference text.

No transcription model or API was run for this lesson. The image shows a checking example, not a screenshot of an app or proof of model accuracy.

## Sources and use conditions

Checked December 10, 2026.

- [OpenAI file transcription guide](https://developers.openai.com/api/docs/guides/speech-to-text) explains audio input, transcription context and checking corrections against the original recording. This exercise does not depend on a specific OpenAI model.
- [Current OpenAI transcription workflows](https://developers.openai.com/api/docs/guides/transcription) are the starting point if you are setting up a new API workflow. Model and endpoint availability can change.
- [OpenAI's transcribe Skill](https://github.com/openai/skills/blob/main/skills/.curated/transcribe/SKILL.md) is a separate local workflow. It requires its own runtime and API credentials; this lesson neither installs nor tests it. Its documented older model defaults are listed for retirement on February 26, 2027 in the [official deprecations page](https://developers.openai.com/api/docs/deprecations). Do not treat this checking exercise as setup instructions for that Skill.

X: [@OrinVance](https://x.com/OrinVance) · Reddit: [OrinVance](https://www.reddit.com/user/OrinVance/) · GitHub: [Orinvance-alt](https://github.com/Orinvance-alt)

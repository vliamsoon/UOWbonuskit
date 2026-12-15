# Video Guide: "Claude Now Builds Your Phone Widgets" (77-second reel with voiceover and sound effects)

**Launch covered:** *Introducing widgets on iOS* (Claude's official YouTube channel)
**Video link:** https://youtu.be/Vyf_xvsn4Os
**Announced:** 14 December 2026
**Format:** 9:16 vertical reel, 1080×1920, 30 fps, 77 s. It has an AI voiceover and sound effects timed to every animation, and captions are burned in, so it also works with the sound off. Audio is mixed to -16 LUFS, the usual loudness for Reels, TikTok and Shorts.
**Made for:** Instagram Reels, TikTok, Facebook Reels, YouTube Shorts and LinkedIn
**Files in this folder**

| File | What it is |
|---|---|
| `claude-ios-widgets-reel.mp4` | The finished video, with voiceover and sound effects |
| `cover.png` | Thumbnail / cover frame |
| `voiceover.json` | The narration script, one line per visual beat. Edit the words here. |
| `voiceover.py` | Makes `voiceover.wav` and `timeline.js` from the script with Kokoro, a free, open-source AI voice that runs on your own computer |
| `voiceover.wav` | The narration track on its own (use it in CapCut if you like) |
| `timeline.js` | When each scene and line starts, so the animation follows the voice |
| `sfx-cues.mjs` | Reads every animation's exact start time from `scenes.html` and writes `sfx-cues.json` |
| `sfx.py` | Generates the sound effects from code (no licensed sounds) and writes `sfx.flac` |
| `sfx.flac` | The sound effects track on its own, lossless |
| `scenes.html` | The animated storyboard the video is rendered from. Edit on-screen text here. |
| `render.mjs` | Script that turns `scenes.html` + `voiceover.wav` + `sfx.flac` into the MP4 |

---

## 1. The launch in one line

> **You can now ask Claude, in a normal chat, to build a custom Home Screen widget for your iPhone or iPad. Describe what you want to see and how it should look, and Claude builds it.**

## 2. Confirmed facts (used in the video)

| Topic | What was announced |
|---|---|
| What | Claude builds **custom Home Screen widgets** from a plain-language description |
| Where you make it | In a normal Claude chat, or start from a template in **Settings › Widgets** |
| Refining | Ask for changes with follow-up prompts ("make it green", "add a Join button") |
| Adding it | Use the normal widget picker: **touch and hold the Home Screen › Edit › Add Widget › Claude** |
| Launch examples | Next-meeting card with a **Join** button · **retro pickleball scoreboard** · meeting-prep card · store-orders widget |
| Data | Each widget can use **one connected app** *or* **websites you approve**. Claude **asks permission** first |
| Freshness | Refreshes about **every 15–60 minutes**, even when the app is closed |
| Who gets it | **Beta** for **Pro, Max and Ultra** plans |
| Requirements | **iOS / iPadOS 26.4 or later** and the latest Claude app. Android is supported too |
| Limits | Building widgets and widget requests **count toward your plan's usage limits** |
| Not yet | Widgets **can't be shared** with other people. **Most finance, health and fitness apps** aren't supported |
| Beta caveat | Claude may not get the widget right on the first try. Refine it with follow-up prompts |

> Not stated in the video because sources disagree: whether the widgets also work on the **iPhone Lock Screen**, and which iOS version the largest widget size needs.

---

## 3. Storyboard and voiceover script

The voice is Kokoro's `af_heart` (a clear, warm US English voice) at 1.1× speed. Each spoken line starts the visual it describes: a widget pops in, or a step card slides up.

| # | Time | Scene (visual) | On-screen text | Voiceover (exact) |
|---|---|---|---|---|
| 1 | 0:00–0:05 | Big headline, a phone icon pops in, "NEW" tag | **NEW** · 14 Dec 2026 / "Claude can now build **your own iPhone widgets**" / "just by asking." | "Big news! Claude can now build your own iPhone widgets… just by asking." |
| 2 | 0:05–0:12 | Chat screen: the prompt types along with the voice, Claude replies with a widget preview | "Describe it in a chat…" / prompt: *"Make me a widget that shows my next meeting with a Join button."* / "…Claude builds it." | "Just describe the widget you want, in a normal Claude chat… and Claude builds it for you." |
| 3 | 0:12–0:20 | Phone Home Screen. Each widget pops in as it is named | "Examples from the launch" · Next meeting + Join · Retro pickleball scoreboard · Store orders | "Here are three examples from the launch. A next meeting card, with a Join button. A retro pickleball scoreboard. And a tracker for your store's orders." |
| 4 | 0:20–0:33 | 3 numbered step cards, one per line | **1** Describe it in a chat (or pick a template in Settings › Widgets) · **2** Refine the look · **3** Hold Home Screen › Edit › Add Widget › Claude | "Making one takes three steps. One. Describe it in a chat, or pick a template in Settings. Two. Refine the look with follow-up prompts. Three. Hold your Home Screen, tap Edit, Add Widget, and choose Claude." |
| 5 | 0:33–0:43 | Icon cards, one per line | "Live data, updates on its own" · 1 connected app or websites you approve · Refreshes every 15–60 min · Asks permission first | "It can pull live data from one connected app, or websites you approve. It refreshes every fifteen to sixty minutes, even when the app is closed. And Claude asks for your permission first." |
| 6 | 0:43–0:52 | BETA tag and 4 tiles | "Who gets it?" · BETA · Pro, Max & Ultra · iOS 26.4+ · iPadOS 26.4+ · Android | "Who gets it? It's in beta for Pro, Max and Ultra plans, on iOS and iPadOS 26.4 or later, and on Android too." |
| 7 | 0:52–1:03 | Checklist cards, one per line | "Good to know" · Uses your plan's usage limits · Can't share widgets (yet) · Most finance & health apps not supported · Beta: may take a few tries | "A few things to know. It uses your plan's usage limits. You can't share widgets yet. Most finance and health apps aren't supported. And it's a beta, so it may take a few tries." |
| 8 | 1:03–1:10 | The prompt types along with the voice, then a KL weather widget pops in | "Try this prompt 👇" / *"Make me a widget that shows today's weather in KL and tells me if I need an umbrella."* | "Try this prompt today. Make me a widget that shows today's weather in KL, and tells me if I need an umbrella." |
| 9 | 1:10–1:17 | End card | "Which widget would you build first?" / "Comment below & follow for practical AI tips" / William Soon · HRDC-certified AI Trainer · williamsoon.com / sources line | "Which widget would you build first? Comment below, and follow for more practical AI tips." |

### Sound effects on beat

Each sound is placed on the frame where its animation starts. All sounds are generated from code (sine waves and filtered noise), so they're original and need no licence.

| Sound | When it plays | Count |
|---|---|---|
| Low **boom** + pop | The opening frame | 1 |
| **Whoosh** (sweeps left to right) | Each scene change | 8 |
| **Pop** | A widget, tag or badge pops in | 8 |
| Soft **tick**, a step higher each time | Each step card, checklist card or tile slides in | 17 |
| **Keyboard clicks** | Each letter as the two prompts type | 119 |
| **"Done" chime** (two notes) | "…Claude builds it." appears | 1 |
| **End chime** (four-note arpeggio) | Your name and williamsoon.com pop in | 1 |

Levels: the effects sit about 10 dB under the voice, so they're clearly heard but never cover a word. Key clicks are the quietest.

### Design rules used
- **Safe zone:** text stays between y = 230 px and y = 1560 px, so Reels and TikTok buttons and captions don't cover it.
- **Palette:** off-white `#F6F4EF` ground, ink `#16161D`, indigo accent `#4F46E5` (matches the UOW AI Toolkit), amber `#F59E0B` for warnings, green `#16A34A` for "Join".
- **Type:** Inter Display (headlines, 72–96 px), Inter (body, 40–52 px), JetBrains Mono (prompts).
- **No official logos.** The phone and widgets are original drawings, so it reads as an independent explainer, not an Anthropic ad.
- **Voice sync:** every element tied to a spoken line appears as that line starts (see `data-beat` in `scenes.html`).
- **Motion:** each element slides up and fades in over 0.5 s. Scenes cross-fade over 0.4 s. A progress bar runs at the top.

---

## 4. Post caption (copy and paste)

```
📱 NEW: Claude can now build your own iPhone & iPad widgets, just by asking.

How it works:
1️⃣ Describe the widget in a Claude chat (or pick a template in Settings › Widgets)
2️⃣ Refine the look with follow-up prompts
3️⃣ Hold your Home Screen › Edit › Add Widget › Claude

✅ Live data from 1 connected app or websites you approve
✅ Refreshes every 15–60 min, even when the app is closed
⚠️ Beta for Pro, Max & Ultra · iOS/iPadOS 26.4+ · Android too
⚠️ Counts toward usage limits · can't share widgets yet

Try this prompt 👇
"Make me a widget that shows today's weather in KL and tells me if I need an umbrella."

Which widget would you build first? Comment below 👇

#Claude #AI #iPhone #Widgets #AITraining #HRDC #Malaysia #Productivity
```

## 5. How to change the video and render it again

**Change the words spoken:** edit `voiceover.json`, then run the voice and the video again.
1. One-time setup: `pip install kokoro-onnx soundfile`, then download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 into a folder.
2. `python voiceover.py --models <that folder>` writes `voiceover.wav` and `timeline.js`. Scenes stretch or shrink to fit the new lines.
   - Other voices: `--voice am_michael` (US male), `--voice bf_emma` (UK female), `--voice bm_george` (UK male). Speed: `--speed 1.0` (slower) to `1.2` (faster).
3. `node sfx-cues.mjs`, then `python sfx.py` moves the sound effects to the new timing (`python sfx.py --level -3` makes every effect 3 dB quieter, `--level 3` louder).
4. `node render.mjs` renders the MP4 with the new voice and effects (needs Node, Playwright and ffmpeg).

**Use your own voice instead:** record each line from the table above, save the recording as `voiceover.wav`, keep `timeline.js` as it is, and render. Or drop the MP4 into CapCut, mute it, and record over it.

**Change on-screen text:** edit `scenes.html`. Preview it in a browser: `scenes.html?t=12` freezes it at 12 s, and no `?t=` plays it.

**No effects?** Delete `sfx.flac` before rendering. **Music:** add a quiet background track in Instagram, TikTok or CapCut from their licensed library, at about 10–15% volume under the voice.

## 6. Sources

- Anthropic / Claude, "Introducing widgets on iOS" (YouTube, Claude channel): https://youtu.be/Vyf_xvsn4Os
- MacRumors, "Claude Can Now Build Custom Home Screen Widgets for iPhone and iPad" (14 Dec 2026): https://www.macrumors.com/2026/12/14/claude-custom-home-screen-widgets-iphone/
- 9to5Mac, "Claude can now make custom iPhone Home Screen widgets" (14 Dec 2026): https://9to5mac.com/2026/12/14/claude-custom-iphone-home-screen-widgets/
- Neowin, "You can now ask Claude to build widgets for your phone's home screen": https://www.neowin.net/news/you-can-now-ask-claude-to-build-widgets-for-your-phones-home-screen/
- TestingCatalog, "Claude builds custom Home Screen widgets on iOS and Android": https://www.testingcatalog.com/claude-builds-custom-home-screen-widgets-on-ios-and-android/
- Claude Help Center, "Use Claude app intents, shortcuts, and widgets on iOS": https://support.claude.com/en/articles/10263469-use-claude-app-intents-shortcuts-and-widgets-on-ios

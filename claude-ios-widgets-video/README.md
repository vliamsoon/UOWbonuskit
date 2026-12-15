# Video Guide: "Claude Now Builds Your Phone Widgets" (58-second reel)

**Launch covered:** *Introducing widgets on iOS* (Claude's official YouTube channel)
**Video link:** https://youtu.be/Vyf_xvsn4Os
**Announced:** 14 December 2026
**Format:** 9:16 vertical reel, 1080×1920, 30 fps, 58 s. Captions are burned in, so it works with the sound off.
**Made for:** Instagram Reels, TikTok, Facebook Reels, YouTube Shorts and LinkedIn
**Files in this folder**

| File | What it is |
|---|---|
| `claude-ios-widgets-reel.mp4` | The finished video |
| `cover.png` | Thumbnail / cover frame |
| `scenes.html` | The animated storyboard the video is rendered from. Edit text here. |
| `render.mjs` | Script that turns `scenes.html` into the MP4 |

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

## 3. Storyboard and script

Captions are the on-screen text. The voice-over column is optional. Read it aloud if you record your own voice over the video.

| # | Time | Scene (visual) | On-screen text | Optional voice-over |
|---|---|---|---|---|
| 1 | 0:00–0:05 | Big headline, a phone icon pops in, "NEW" tag | **NEW** · 14 Dec 2026 / "Claude can now build **your own iPhone widgets**" / "just by asking." | "Big update: Claude can now build widgets for your iPhone, just by asking." |
| 2 | 0:05–0:12 | Chat screen: a prompt types itself, Claude replies with a widget preview | "Describe it in a chat…" / prompt: *"Make me a widget that shows my next meeting with a Join button."* / "…Claude builds it." | "You just describe the widget in a normal Claude chat, and Claude builds it for you." |
| 3 | 0:12–0:21 | Phone Home Screen. Widgets pop in one by one | "Examples from the launch" · Next meeting + Join · Retro pickleball scoreboard · Store orders | "Anthropic's examples: a next-meeting card with a Join button, a retro pickleball scoreboard, and a store-orders tracker." |
| 4 | 0:21–0:30 | 3 numbered step cards | **1** Describe it in a chat (or pick a template in Settings › Widgets) · **2** Refine the look with follow-up prompts · **3** Hold the Home Screen › Edit › Add Widget › Claude | "Three steps: describe it, refine it, then add it from the widget picker like any other widget." |
| 5 | 0:30–0:37 | Icons with short lines | "Live data" · 1 connected app or websites you approve · Refreshes every 15–60 min, even when the app is closed · Claude asks permission first | "It can pull live data from one connected app or websites you approve, and it refreshes on its own." |
| 6 | 0:37–0:43 | Big badges | "Who gets it?" · BETA · Pro, Max & Ultra · iOS 26.4+ · iPadOS 26.4+ · Android too | "It's in beta for Pro, Max and Ultra users on iOS 26.4 or later, and on Android too." |
| 7 | 0:43–0:49 | Checklist with amber marks | "Good to know" · Counts toward your usage limits · Can't share widgets yet · Most finance & health apps not supported · Beta: may take a few tries | "A few limits: it uses your plan's usage, you can't share widgets yet, and it's still beta." |
| 8 | 0:49–0:54 | "Try this prompt" card types itself, then a KL weather widget pops in | *"Make me a widget that shows today's weather in KL and tells me if I need an umbrella."* | "Try this prompt: a weather widget for KL that tells you when to bring an umbrella." |
| 9 | 0:54–0:58 | End card | "Which widget would you build first?" / "Comment below & follow for practical AI tips" / William Soon · HRDC-certified AI Trainer · williamsoon.com / sources line | "Which widget would you build first? Comment below, and follow for more practical AI tips." |

### Design rules used
- **Safe zone:** text stays between y = 230 px and y = 1560 px, so Reels and TikTok buttons and captions don't cover it.
- **Palette:** off-white `#F6F4EF` ground, ink `#16161D`, indigo accent `#4F46E5` (matches the UOW AI Toolkit), amber `#F59E0B` for warnings, green `#16A34A` for "Join".
- **Type:** Inter Display (headlines, 72–96 px), Inter (body, 40–52 px), JetBrains Mono (prompts).
- **No official logos.** The phone and widgets are original drawings, so it reads as an independent explainer, not an Anthropic ad.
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

1. Edit the text inside `scenes.html`. Each scene is a `<section class="scene" data-start=… data-end=…>`.
2. Preview it in a browser: open `scenes.html?t=12` to freeze it at 12 s, or open it with no `?t=` to play it.
3. Render it: `node render.mjs` writes the frames and `claude-ios-widgets-reel.mp4` (needs Node, Playwright and ffmpeg).
4. Add music in Instagram, TikTok or CapCut using their licensed sound library. The MP4 has a silent audio track on purpose.

## 6. Sources

- Anthropic / Claude, "Introducing widgets on iOS" (YouTube, Claude channel): https://youtu.be/Vyf_xvsn4Os
- MacRumors, "Claude Can Now Build Custom Home Screen Widgets for iPhone and iPad" (14 Dec 2026): https://www.macrumors.com/2026/12/14/claude-custom-home-screen-widgets-iphone/
- 9to5Mac, "Claude can now make custom iPhone Home Screen widgets" (14 Dec 2026): https://9to5mac.com/2026/12/14/claude-custom-iphone-home-screen-widgets/
- Neowin, "You can now ask Claude to build widgets for your phone's home screen": https://www.neowin.net/news/you-can-now-ask-claude-to-build-widgets-for-your-phones-home-screen/
- TestingCatalog, "Claude builds custom Home Screen widgets on iOS and Android": https://www.testingcatalog.com/claude-builds-custom-home-screen-widgets-on-ios-and-android/
- Claude Help Center, "Use Claude app intents, shortcuts, and widgets on iOS": https://support.claude.com/en/articles/10263469-use-claude-app-intents-shortcuts-and-widgets-on-ios

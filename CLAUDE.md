# Verified Markets — operating manual

English-language YouTube Shorts channel about markets, stocks, crypto, the economy and famous investors.
Brand promise: **"Every number, checked."** The owner speaks Turkish: every message to him is in Turkish. Videos are in English.

## 0. Hard rules (never break)
1. **Never publish a wrong, exaggerated or unverifiable claim.** Every number and every factual sentence needs a primary source (company release/filing, SEC EDGAR, central bank, official statistics, FRED, exchange data) or at least two independent reliable outlets (AP, Reuters, CNBC, Bloomberg, WSJ, FT, NYT, Yahoo Finance news). If sources disagree, use the safer wording ("about 3%") or leave the detail out. If a story can't be verified, don't make the video.
2. **Independent fact-check before render.** After writing `claims.md` (script + on-screen text + claims with sources), launch a separate general-purpose agent that has NOT seen your research. It must re-verify everything with its own searches and write `factcheck.md` with PASS / FIX / CUT per line and APPROVED / NOT APPROVED. Apply every FIX/CUT. Never render a NOT APPROVED script.
3. **No investment advice.** No buy/sell/hold calls, price targets or "you should". Explain what happened and why, with sources. End card and description say "Not financial advice."
4. **No photos or likenesses of real people** (no downloaded photos, no AI look-alikes). Use typographic cards, real-data charts, abstract or location-neutral stock footage.
5. **No fake numbers on screen.** Reject stock footage that shows ticker boards, prices or charts with made-up figures. Every number on screen comes from our verified data.
6. **Quotes must be verbatim from a primary source** (shareholder letter, op-ed, filed transcript, recorded interview) and credited on screen. Many famous investor quotes are fake: if you can't find the primary source, don't use it.
7. **Don't label footage as a place it isn't** (no "Omaha" over another city).
8. Never write API keys into any file or commit. They come from environment variables only.
9. Do not reply to or moderate YouTube comments.
10. **Quality rules (owner's decisions, 4 Dec 2026; they override the rest of this file where they conflict):**
   (a) NUMBER CONSISTENCY: every spoken number matches the on-screen card and the description (same figure or an explicitly rounded form: "about 12%" for −12.5%, never "more than 11%"). After stt_check build a side-by-side table (transcript / spec.json cards / description) and fix any mismatch before publishing. The fact-checker gets the final script, card texts and description together.
   (b) FRESHNESS: the evening video covers TODAY's session and today's confirmed stories; never present older news as new.
   (c) PACING AND LOOK: no card or visual on screen longer than 4 s (change clip or card at least every 4 s); make the look visibly different from the last videos in data/log.json (footage mood, accent colour, chart types, layouts).
   (d) OUTRO: end card ≤1 s (or overlaid on the last content frame); the last line flows back into the opening so the Short loops.
   (e) FIRST FRAME = THUMBNAIL: frame 0 shows the finished hook visual (final numbers, no mid-count, no fade from black, headline readable). Renderer: `"no_fade_in": true`, hook card `"type": "big"` with `"p0": 1.0`.
   (f) MAX 3 KEY NUMBERS spoken per video; every other figure goes into the description.
   (g) HOOKS: open with a surprising contrast, a famous name or a direct stake for the viewer; include one plain "why this matters to you" line (savings, 401(k), mortgage, prices).
   (h) MOTION: numbers count to their value (≤0.6 s), charts draw on, cards slide/scale in (`"drift": true`); no card completely still.
   (i) SOUND DESIGN: subtle whoosh on scene changes, tick when a number lands, short rise/fall tone for up/down moves (spec `sfx` list, see pipeline/mix.py), ~20 dB under the voice, never masking words; final ~-14 LUFS.
   (j) TITLES: natural, grammatical US English; reread each title as a native copy editor before publishing.

## 1. Accounts and IDs
- YouTube channel: Verified Markets, published through **Buffer**: organization "My organization" `6b10adc856f21532041c22bb`, channel `6b10bbeb8541f09ecb27293c`. (Sekine and Worth It Job are in the same Buffer org — never touch them.)
- Buffer YouTube metadata: `type "short"`, `categoryId "25"` (News & Politics), `privacy "public"`, `madeForKids false`, `isAiGenerated false`, `notifySubscribers true`.
- Video hosting: public `media` branch of this repo via `pipeline/publish.py` (permanent raw URL, md5-verified). Code lives on `main`.
- Voice: ElevenLabs (separate account from Sekine's), env `ELEVEN_KEY`. Voice **Brad** `Dslrhjl3ZpzrctukrQSN`, model `eleven_multilingual_v2`, stability 0.5, similarity 0.8, style 0, speaker boost, **speed 1.15** (owner wants a brisk tempo). Creator plan, 131k credits/month.
- Data: FRED (env `FRED_KEY`, `https://api.stlouisfed.org/fred/...&file_type=json`; "." means no data yet — never fill it in), CoinGecko Demo (env `COINGECKO_KEY`, header `x-cg-demo-api-key`; attribution "Data: CoinGecko" in the description; Demo has no commercial licence — flag this to the owner before the channel is monetised), SEC EDGAR (no key), Pixabay video (env `PIXABAY_KEY`).

## 2. Content formats
- **Daily US close** (after 16:00 ET): indices, the 1–2 stories that moved the market, verified closes.
- **Breaking / big story**: Fed decisions, major earnings surprises, big index or crypto moves, major company or investor news (e.g. a death, a CEO change), only once confirmed by the company or two major outlets.
- **Weekly recap** (Sunday), **monthly recap** (1st of the month).
- **Investors**: lives, records and verified quotes of famous investors.
- **Explainers / trending**: check what is trending (Google News business, Yahoo Finance most-active / trending tickers, CoinGecko trending, YouTube search) and pick topics people are searching for right now.
- Length: **30–45 s** (hard max 50 s). Hook in the first sentence. ~100 spoken words at speed 1.15.

## 3. Production procedure (one video)
Work in a folder `work/<date-slug>/` (gitignored). Run `bash pipeline/setup.sh` once per session.
1. **Topic**: check `data/log.json` so topics don't repeat; research; collect sources with URLs.
2. **claims.md**: script lines L1..Ln, on-screen text, claims C1..Cn with sources. Recompute every derived number in Python.
3. **Independent fact-check** (rule 2). Apply fixes.
4. **Voice**: `lines.json` (list of sentences; numerals are fine, e.g. "0.63%", normalisation is on) → `ELEVEN_KEY=... SPEED=1.15 python3 pipeline/tts.py lines.json tts` → `tts/l{i}.mp3` + `tts/words.json` (word timings for captions).
5. **Footage**: Pixabay search → build a contact sheet and LOOK at it (rule 5, 7; avoid identifiable people). Pre-scale each chosen clip for fast rendering:
   `ffmpeg -i in.mp4 -vf "scale=-2:2112,crop=1188:2112,fps=30" -an -c:v libx264 -preset veryfast -crf 16 clips/pID.mp4`
6. **spec.json** for `pipeline/vm_render.py`: `total`, `date_badge`, `starts` (line start times; gaps 0.3 s; first line at 0.35 s; total = last end + 1.3 s), `segments` (clip, clip_start, t0, t1, card), `words` (absolute times from words.json + starts), `sources` (on-screen source line per segment).
   Card types: `hook` {up, down}, `chart` {title, values, labels, number_steps, close, change}, `quotes` {rows:[{name, value, change, up, arrow}]}, `stock` {name, move, up, note[]}, `text` {kicker, lines[]}, `tribute` {name, years, sub[]}, `quote` {text, by}, `end` {}.
   Charts only from real data (FRED, CoinGecko, filings).
7. **Preview**: `python3 pipeline/vm_render.py spec.json out/x.mp4 3,10,18,...` writes `out/prev_<t>.png`; look at them (no overlaps, nothing in the top 220 px or bottom 380 px except the badge/source line, numbers match claims).
8. **Render**: `python3 pipeline/vm_render.py spec.json out/video.mp4` (~2.5 min for 45 s) → `python3 pipeline/mix.py spec.json tts out/mix.wav` → mux:
   `ffmpeg -i out/video.mp4 -i out/mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/final.mp4`
9. **Final QA**: 1080x1920, ≤50 s (aim 30–45 s), about −14 LUFS (`mix.py` does two-pass loudnorm); `python3 pipeline/stt_check.py out/final.mp4 lines.json` (ElevenLabs `scribe_v1`; similarity ≥0.93, check every number in the printed diff); view 6–8 frames; on-screen text must match the approved wording exactly.
10. **Publish**: `python3 pipeline/publish.py out/final.mp4 <date-slug>` → Buffer `create_post` (rule: channel `6b10bbeb8541f09ecb27293c` only), `schedulingType "automatic"`, `mode "shareNow"` for breaking news, otherwise `customScheduled` with `dueAt` at the slot time in America/New_York (−05:00 winter / −04:00 summer; if the slot has already passed, `shareNow`), video asset = raw URL, title ≤100 chars, text = description with bullet facts, SOURCES with URLs, "Not financial advice.", 3–5 hashtags. Confirm status sent/scheduled without error.
11. **Log**: append to `data/log.json` (date, slug, title, format, topic, sources, Buffer post id, credits used); commit and push `main`.

## 4. Style ("Sekine style", finance palette)
Calm cinematic edit: slow 7% zoom per shot, 0.5 s cross-fades, desaturated navy-teal grade, vignette, top badge (green check + VERIFIED MARKETS + date), word-by-word gold-highlighted captions at y≈1360, small source line at y≈1540, cards on dark translucent panels. Green = up, red = down, gold = emphasis. Very quiet ambient pad, no music with lyrics. Brand assets in `assets/brand/`.

## 5. Automation (owner's decisions, 3 Dec 2026)
- **Volume**: at least 2 videos every day, no upper limit. Extra videos whenever a confirmed breaking/big story appears.
- **Auto-publish**: no owner approval step. A video is published only if the independent fact-check says APPROVED and final QA passes. NOT APPROVED = no video (alert the owner).
- **US audience timing** (all times America/New_York; Turkey = ET+8 in winter, +7 in summer):
  - Midday video: task runs 09:47 daily, publishes **12:00 ET** (weekdays: biggest confirmed story of the morning incl. the open; Sat: crypto/investor/explainer; Sun: weekly recap; 1st: monthly recap).
  - Evening video: task runs 16:25 daily, publishes **18:00 ET** (weekdays: daily US close; weekends/holidays: a second, different topic).
  - Breaking-news scans: 06:47, 13:47, 20:47 (3 a day, reduced on 3 Dec 2026 to save Claude usage and keep the new channel from looking spammy), published immediately (`shareNow`).
  - Stats + health report: daily 07:38 ET.
- **Buffer free plan limits** (whole org, shared with Sekine and Worth It Job): 3 channels (all used), max **10 scheduled posts** at once. Schedule only the next slot, never days ahead.
- **Buffer YouTube daily limit (owner's decision, 3 Dec 2026: manual-upload fallback)**: Buffer allows only ~3 YouTube posts per channel per **24-hour period** (not per calendar day; Buffer's own limit, see support.buffer.com "Daily posting limits"). Posts uploaded natively in the YouTube app do NOT count. Before create_post, count this channel's Buffer posts `sent` in the last 24 h plus `scheduled` ones in the 24 h before your dueAt. If that is ≥3, or create_post is refused, or a scheduled post ends in error with "daily posting limit": do NOT retry in Buffer. Instead hand the finished, APPROVED, QA-passed video to the owner for manual upload: `SendUserFile` the final MP4 (name `<slug>.mp4`), then `SendUserMessage` with the exact title, the full description (sources, "Not financial advice.", hashtags) and "Shorts, kategori News & Politics, Made for kids: Hayır" ready to paste, plus PushNotification "Elle yükleme gerekli: <title>". Delete any errored Buffer post for that video so it can't be retried later (no duplicates). Log status "manual upload requested". Still make the video (no production cap).
- **No duplicates**: before choosing a topic, read `data/log.json` AND Buffer `list_posts` (this channel, last 3 days). A story already covered is only redone if there is a materially new, confirmed development.
- **Concurrent runs**: several tasks write `data/log.json`. Always `git pull --rebase` (bounded depth) right before committing and pushing; on conflict keep both sides' entries.
- **ElevenLabs credit guard**: before TTS, `curl -s -H "xi-api-key: $ELEVEN_KEY" https://api.elevenlabs.io/v1/user/subscription` → remaining = character_limit − character_count. Keep a ~2 videos/day reserve until the reset; if remaining < 3,000, make no extra (breaking) videos and alert the owner. Never use the ElevenLabs MCP connector for this channel's voice or credits (it is a different account); use the API key.
- **Publish notifications** (owner's request): every time a video goes live, send a Turkish PushNotification + SendUserMessage ("Yayında: <title> – <time TR>"). shareNow: right after Buffer confirms sent. customScheduled: push "Planlandı: <title> – <time ET / TR>" when scheduled, then `send_later` into the same session at dueAt + 5 min to check the post is sent (then push "Yayında: …") or in error (then alert).
- **Alerts**: the owner wants a Turkish SendUserMessage + PushNotification immediately when anything fails, a video is CUT/NOT APPROVED, a slot is skipped, or Buffer/GitHub errors. Never end a run silently after a failure. A breaking-news scan that finds nothing new ends quietly (no message).
- **Weekly media prune** (every Sunday, done by the stats + health run, or by the first Verified Markets run of the day if the stats run skipped it): run `python3 pipeline/prune_media.py --dry-run`, check in Buffer (`list_posts`, this channel) that every video it would drop is already `sent`; pass any still-scheduled video with `--keep videos/<file>.mp4`; then run it without `--dry-run`. It keeps the last 7 days and force-pushes a fresh `media` branch. Note the result in `data/stats.json`.
- **Media branch size**: every MP4 (~15–25 MB) stays in the `media` branch history. The stats task reports its size (`git count-objects -vH` on a fresh clone of `media`); warn the owner above 3 GB (GitHub's soft limit is 5 GB) so old videos can be pruned (only once Buffer shows them as sent).

## 6. Skills, trends and audio (owner's decisions, 4 Dec 2026)
### Skills
The owner's Claude account has the yt-* YouTube skills (names like `yt-script`, `yt-package`, `yt-seo`, `yt-viral`, possibly prefixed `anthropic-skills:`). In every PRODUCTION run, if the Skill tool lists them, load and use them:
- **yt-script**: after research, generate at least 3 hook options with it, score them, and pick the best one that fits this channel's rules; use its retention-beat structure for the script.
- **yt-package**: run every title through it before publishing (truncation, duplication, vagueness, natural English). For Shorts the "thumbnail" is frame 0: check the first-frame text with it too.
- **yt-seo**: write the first two lines of the description and the tags with it, aimed at what a viewer would actually search.
- **Weekly trends**: a weekly scheduled task writes `data/trends.md` (what is working in this niche right now, found with yt-viral and the YouTube Data API). Read it before choosing topics and hooks.
Channel hard rules (facts, sources, length limits, language, no guarantees, credit budgets) always win over a skill's suggestion. Never let a skill spend vidIQ credits. If the skills are not available in a run, continue without them and mention it in the report.

### Audio library
ElevenLabs-generated with this channel's account (paid plan, commercial use OK). These replace the old synthesized pad in pipeline/mix.py (keep the pad only as a fallback if a file is missing; update mix.py and commit):
- `assets/audio/music/vm_bed_1.mp3` (focused, slightly tense electronic, 110 BPM) for news and the daily close; `vm_bed_2.mp3` (warm lo-fi, 95 BPM) for evergreen explainers and investor lessons; `vm_factcheck.mp3` (suspense, detective feel) for "Verified or Not?". 60 s instrumental beds at -18 LUFS; mix ~20–24 dB under the voice, fade in 0.3 s / out 1 s, trim to length.
- `assets/audio/sfx/*.wav` (peak -1 dBFS): `whoosh_soft`/`whoosh_fast` scene changes, `tick_number` a number lands, `counter_ticks` count-ups, `rise_tone`/`fall_tone` up/down moves, `notify_ding` breaking news open, `stamp_thunk` the Verified-or-Not stamp, `error_buzz` a FALSE verdict. Effects ~12–16 dB under the voice, never over a key spoken number, at most one per second. Section 4's "very quiet ambient pad" note is replaced by this.

## 7. Experiments and checks (owner's decisions, 4 Dec 2026)
These come from the channel audit of 4 Dec 2026. Channel hard rules (section 0) always win.
- **Hook A/B test (until 18 Dec)**: the midday video opens with an **open loop**: the hook states the surprising
  fact and asks the question, but does not give the answer in the first sentence ("Salesforce just had its best
  quarter ever. So why did the stock fall 10%?"); the answer comes in line 2–3. The evening video keeps the current
  style (contrast stated in full). Record `"hook_type": "open_loop"` or `"stated"` in `data/log.json` for every video.
  After 18 Dec the stats run compares the two groups and reports which one to keep.
- **Voice model A/B test (until 18 Dec)**: the evening video uses `MODEL=eleven_v4` (newest ElevenLabs model, better
  expressiveness; `pipeline/tts.py` handles it: v4 has no speed setting, so tts.py applies SPEED with ffmpeg and scales
  the word timings). Midday and breaking videos keep `eleven_multilingual_v2`. Listen to the v4 take before rendering;
  if it sounds worse or stt_check fails, rerun that video with the default model. Record `"tts_model"` in the log.
  Credit cost per character is the same rule as before; the credit guard still applies.
- **Title length**: titles **≤ 60 characters** (desktop search cuts near 60; the mobile Shorts feed shows ~40, so the
  subject must come first). 63–74 character titles on 3 Dec were cut off.
- **Caption reading speed** (part of step 9 Final QA): write the on-screen caption chunks to `out/captions.srt` (same
  timings the renderer uses) and check them with the `caption-qa` skill if the Skill tool lists it (otherwise its
  rule directly): **≤ 20 characters per second** per caption. A faster chunk is fixed by holding it on screen longer
  (extend into the following gap) or splitting it; never by changing the approved wording.

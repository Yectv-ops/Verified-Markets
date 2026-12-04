# Independent fact-check: 2026-12-04 US close (evening)

Checker: independent agent, own searches. I did not read claims.md. Checked at about 16:45–17:00 ET, Dec 4, 2026.

## Sources used
- [AP] AP final close story (published about 4:15 p.m. ET): https://www.newsitem.com/ap/business/sharp-drops-for-nvidia-and-other-ai-stocks-wipe-out-wall-streets-gain-for-the/article_99d4faa5-bdfb-5716-9cf5-a353d4547430.html. S&P 500 −108.91 (−1.5%) to 7,297.07; Dow −396.08 (−0.8%) to 50,760.79; Nasdaq −586.24 (−2.4%) to 24,186.78. Broadcom about −7.9% and AMD about −8%. WSJ OpenAI report. Jobs −6,000 vs +90,000 expected. Fed "widely expected to raise" at its next meeting.
- [KIP] Kiplinger, Dec 4, 2026 close: https://www.kiplinger.com/investing/stocks/nasdaq-drops-586-points-as-openai-sinks-tech-stocks-stock-market-today. NVDA −7.8% after the Semafor 10-Q delay report. WSJ: OpenAI ended November at $50B annualized revenue. Jobs −6,000 vs +90,000 expected; unemployment 4.0% (from 4.1%). Markets priced in a hike at next week's meeting.
- [RTR] Reuters via Yahoo Finance, Dec 4: https://finance.yahoo.com/technology/ai/articles/wall-st-futures-retreat-openai-103740450.html. Semafor said Nvidia "was expected to delay its 10-Q filing"; NVDA about −7.7% (morning). WSJ: OpenAI "falling behind its internal targets for fourth-quarter revenue". The economy "unexpectedly lost jobs in November"; unemployment 4.0%. Traders expect a hike next week.
- [YF] Yahoo Finance live blog (intraday, about 2:10 p.m., not used for closes): https://finance.yahoo.com/markets/live/stock-market-today-friday-december-4-dow-sp-500-nasdaq-openai-november-jobs-report-140951828.html. OpenAI about $50B annualized, below its internal target. Payrolls −6,000 vs +90,000 expected; unemployment 4.0%. "Markets have already priced in a rate hike" (RSM).
- [FRED] SP500 (API): Dec 3 close 7,405.98. Dec 4 is not in FRED yet. Nov 26 = "." (Thanksgiving: skip it, never fill it). PAYEMS Nov 159,209 vs Oct 159,215 = −6 (thousand). UNRATE Nov 4.0. Both BLS data, released Dec 4.
- [CONC] Index concentration: https://finance.yahoo.com/markets/article/ai-mania-is-fueling-bubble-like-concentration-in-the-sp-500-135754198.html and https://247wallst.com/investing/2026/10/07/three-stocks-are-now-21-of-the-sp-500-the-most-ever/ (Nvidia, Apple and Microsoft are about 21% of the S&P 500).
- Not reachable: federalreserve.gov FOMC calendar (fetch blocked). "Next week" Fed meeting is confirmed by AP, Kiplinger and Reuters instead.

Recomputed in Python: S&P (7,297.07 − 7,405.98)/7,405.98 = −1.47% → −1.5% ✔. Dow 396.08/51,156.87 = −0.77% → −0.8% ✔. Nasdaq 586.24/24,773.02 = −2.37% → −2.4% ✔. NVDA −7.8% (KIP final) → "about 8%" ✔.

## Script
| Line | Verdict | Note / replacement |
|---|---|---|
| L1 "Nvidia lost about 8% today, and it dragged the whole market down." | **FIX** | "About 8%" is correct (−7.8% KIP). "Dragged the whole market down" is an exaggeration. The sell-off hit AI stocks broadly: AMD about −8% and Broadcom about −7.9% (AP), with the OpenAI report as a second driver. → **"Nvidia lost about 8% today, leading a sell-off in AI stocks."** |
| L2 "It slid after a report that its quarterly filing could be delayed." | PASS | RTR, KIP (Semafor report on the 10-Q). "Could be delayed" is safely hedged. |
| L3 "Then the Wall Street Journal said OpenAI is falling short of its own revenue target." | PASS | RTR, AP, KIP, YF. |
| L4 "The Nasdaq fell 2.4%, and the S&P 500 lost 1.5%." | PASS | AP, KIP final closes; FRED recompute. |
| L5 "The Dow held up better, but it still closed lower." | PASS | AP, KIP: Dow −0.8%. |
| L6 "...the economy unexpectedly lost jobs in November." | PASS | RTR ("unexpectedly"), KIP/YF (+90k expected), FRED PAYEMS −6k. |
| L7 "...a few tech giants are a big slice of the S&P 500, so if your 401(k) tracks it, you feel days like this." | PASS | Qualitative and supported by CONC. Not advice. |
| L8 "The Fed meets next week, and markets still expect a rate hike." | PASS | AP, KIP, RTR, YF. |
| L9 "So watch the one chipmaker that moves everything." | **FIX** | "Moves everything" is an exaggeration (see L1). → **"So all eyes stay on one chipmaker."** This still loops into L1 "Nvidia lost…". |

## On-screen
| Card | Verdict | Note / replacement |
|---|---|---|
| S1 hook: "US CLOSE · DEC 4" / "NVIDIA" / "≈ −8%" / "dragged the market down" | **FIX** | Change the sub to **"led an AI stock sell-off"** to match L1. The rest PASS. |
| S2 "Report: quarterly filing / could be delayed" | PASS | RTR, KIP. |
| S3 "OpenAI falling short / of its revenue target" | PASS | RTR, AP. |
| S4 "NASDAQ −2.4%", "S&P 500 −1.5%" | PASS | AP, KIP. |
| S5 S&P 500 chart: FRED Nov 24 – Dec 3 + Dec 4 close, "−1.5%" | PASS (condition) | Dec 4 = 7,297.07 (AP final). Nov 26 must be **omitted** (FRED "."), not interpolated. |
| S6 "Held up better / but closed lower" | PASS | AP. |
| S7 "Economy unexpectedly / lost jobs" | PASS | RTR, FRED. |
| S8 "A few tech giants = / a big slice of the S&P 500 / → your 401(k)" | **FIX** (source line only) | Wording PASS. Its source line "Kiplinger, Reuters" does not support the concentration claim. Use **"Source: Yahoo Finance, Reuters"** on S8 and add the CONC Yahoo URL to the description SOURCES. |
| S9 "Fed meeting: / rate hike expected" | PASS | AP, KIP, RTR. |
| End card | PASS | Includes "Not financial advice." |
| Source lines | PASS except S8 (above) | |

## Title and description
| Item | Verdict | Note / replacement |
|---|---|---|
| Title "Nvidia Drags the Nasdaq Down 2.4% \| US Close, Dec. 4" (52 chars) | **FIX** | Attributing the whole Nasdaq drop to Nvidia alone is an exaggeration (AMD, Broadcom and others fell too). → **"Nvidia Leads AI Sell-Off, Nasdaq Falls 2.4% \| Dec. 4"** (52 chars) |
| Intro paragraph | PASS | "leading a sell-off in AI stocks" is accurate. |
| S&P 500 −1.5% to about 7,297 | PASS | AP 7,297.07. |
| Dow −396 points (−0.8%) to about 50,760 | PASS | AP 50,760.79 / −396.08; KIP. |
| Nasdaq −2.4% to about 24,186 | PASS | AP 24,186.78; KIP. |
| Nvidia about −8%, Semafor report, expected to delay its 10-Q (Reuters) | PASS | RTR, KIP. |
| WSJ: OpenAI about $50B annualized at end of November, short of its internal Q4 target | PASS | KIP, YF ($50B); RTR, AP (Q4 target). |
| Jobs −6,000 vs about 90,000 expected; unemployment 4.0% | PASS | FRED PAYEMS/UNRATE (BLS); KIP; YF. |
| Fed meets next week; markets still expect a hike | PASS | AP, KIP, RTR. |
| SOURCES list | FIX | Add the CONC Yahoo Finance URL (see S8). The Yahoo live URL is an intraday blog: fine as a source for the jobs, OpenAI and Fed facts, but not for the closes (the closes come from AP and Kiplinger). |
| "Not financial advice." + hashtags | PASS | |

## Consistency and advice
Spoken, on-screen and description numbers match (about 8% / ≈ −8% / about −8%; 2.4%; 1.5%). Nothing is a buy, sell or hold call; "watch" in L9 is replaced anyway.

## FIX list (apply all)
1. L1 → "Nvidia lost about 8% today, leading a sell-off in AI stocks."
2. L9 → "So all eyes stay on one chipmaker."
3. S1 sub → "led an AI stock sell-off"
4. S8 source line → "Source: Yahoo Finance, Reuters"; add https://finance.yahoo.com/markets/article/ai-mania-is-fueling-bubble-like-concentration-in-the-sp-500-135754198.html to the description SOURCES.
5. Title → "Nvidia Leads AI Sell-Off, Nasdaq Falls 2.4% | Dec. 4"
6. S5 chart: skip Nov 26 (no data); Dec 4 point = 7,297.07.

No CUTs.

VERDICT: APPROVED (with FIXes 1–6 applied)

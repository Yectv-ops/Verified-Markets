# Fact-check: "Warren Buffett has died" (Verified Markets Short, for 3 Dec 2026)

Checked on 2026-12-03. I did not rely on the writer's source list (C1–C9). I checked each claim against primary sources where they exist (Berkshire's own releases and Greg Abel's 2025 shareholder letter) and against independent outlets.

## Primary sources used
- Berkshire release, 1 Dec 2026, "Berkshire Hathaway Announces the Passing of Warren E. Buffett, its Chairman Emeritus": https://www.berkshirehathaway.com/news/dec0126.pdf (also linked from https://www.berkshirehathaway.com/dec0126.pdf). Dated Omaha, December 1, 2026. It says Buffett "passed away peacefully today", aged 96. It gives no cause and no place of death.
- Berkshire 2026 news index: https://www.berkshirehathaway.com/news/2026news.html
- Greg Abel's 2025 letter to shareholders (published 28 Feb 2026): https://www.berkshirehathaway.com/letters/2025ltr.pdf. Its "Berkshire's Performance vs. the S&P 500" table shows:
  - Compounded Annual Gain, 1965–2025: Berkshire per-share market value **19.7%**; S&P 500 with dividends included **10.5%**.
  - Overall Gain, **1964–2025**: Berkshire **6,099,294%**; S&P 500 **46,061%**.
  - Table note: "Data are for calendar years with these exceptions: 1965 and 1966, year ended 9/30; 1967, 15 months ended 12/31."
- Berkshire release, 16 Nov 2026 (Thanksgiving message): https://www.berkshirehathaway.com/news/nov1626.pdf. It says: "All my Berkshire shares will be donated to the four foundations".

## Independent outlets confirming the death
- ABC News, 1 Dec 2026: https://abcnews.com/US/warren-buffett-legendary-investor-philanthropist-dies-age-96/story?id=138581758
  - Berkshire confirmed the death and said he "passed away peacefully". He died on Tuesday, aged 96.
  - Born 30 Aug 1930 in Omaha.
  - Calls Berkshire then "a struggling textile mill".
  - Says he "pledged to give away 99% of his multibillion dollar fortune".
  - Names Greg Abel as CEO.
- Global News, with files from AP and Reuters: https://globalnews.ca/news/12174487/warren-buffett-death/
  - Says Berkshire's statement on its website said he "passed away peacefully".
  - Says he took control of the company in 1965 and turned "a failing New England textile mill" into a "$1.1 trillion conglomerate".
- The National, 1 Dec 2026: https://www.thenationalnews.com/opinion/obituaries/2026/12/01/warren-buffett-obituary/
  - Age 96; born 30 Aug 1930; took control of Berkshire in 1965; Abel "replaced Mr Buffett as chief executive this year".
- Washington Post: https://www.washingtonpost.com/business/2026/12/01/warren-buffett-dies-abridged-obituary/305d39cc-ede5-11f1-9a60-dca748881cec_story.html (could not fetch; search result only).
- NPR: https://www.npr.org/2026/12/01/nx-s1-1001421/warren-buffett-investor-obituary-berkshire-hathaway (could not fetch; search result only).

## Other checks
- **Day of the week:** Python confirms 1 Dec 2026 was a Tuesday.
- **CEO handover:** Abel became CEO on 1 Jan 2026.
  - Irish Times, 1 Jan 2026: https://www.irishtimes.com/business/2026/01/01/warren-buffett-hands-over-berkshire-hathaways-reins-to-greg-abel/
  - NPR, 1 Jan 2026: https://www.npr.org/2026/01/01/nx-s1-5661491/warren-buffett-officially-retires-as-berkshire-hathways-ceo
  - Abel signed the Feb 2026 letter as CEO.
  - Buffett became Chairman Emeritus on 18 Sep 2026: https://www.berkshirehathaway.com/news/sep1826.pdf
- **Quote:** Buffett's op-ed "Buy American. I Am." ran in the New York Times. It was dated 16 Oct 2008 online and printed on 17 Oct 2008. The exact text is: "A simple rule dictates my buying: Be fearful when others are greedy, and be greedy when others are fearful."
  - CNN Money, 17 Oct 2008: https://money.cnn.com/2008/10/17/news/economy/buffett_op_ed/
  - Reason, 17 Oct 2008: https://reason.com/2008/10/17/the-oracle-of-omaha-says-buy-a/
- **Recomputed in Python:**
  - Berkshire: $100 × (1 + 60,992.94) = **$6,099,394**, about $6.1 million. Correct.
  - S&P 500: $100 × (1 + 460.61) = **$46,161**. Correct.
  - Implied annual rates over 61 years: 19.80% and 10.58%. These match the published 19.7% and 10.5% within rounding.
  - 19.7 ÷ 10.5 = 1.88×, so "almost double" the annual rate is fair.
  - Caveat: the difference in final wealth is about 132×, not 2×. The script does not claim 2× for wealth, so this is fine.
- **Start date:** Berkshire labels the overall-gain row "1964–2025". The 1965 figure covers the fiscal year ended 30 Sep 1965, so the base date is about 30 Sep 1964, not 31 Dec 1964. "End of 1964" is therefore slightly inaccurate (see L4).

## Line-by-line verdicts

**L1 — PASS.** "Warren Buffett, the Oracle of Omaha, has died at 96. Berkshire Hathaway said he passed away peacefully on Tuesday."
- Berkshire's own release dated 1 Dec 2026 (a Tuesday) says "passed away peacefully today", aged 96.
- ABC, Global News (AP/Reuters files), The National, the Washington Post and NPR all confirm.
- The line says nothing about cause or place of death. Good: neither has been disclosed, and the script must not speculate about either.

**L2 — PASS.** "In 1965, he took control of Berkshire, a struggling textile maker, and built it into one of the largest companies in America."
- Control in 1965: Global News and The National.
- "Struggling textile mill": ABC. "Failing New England textile mill": Global News.
- Global News calls it a "$1.1 trillion conglomerate", so "one of the largest companies in America" is fair.

**L3 — PASS.** "From 1965 through 2025, Berkshire's stock compounded at nearly 20% a year, almost double the S&P 500's 10.5%."
- The 2025 letter gives 19.7% vs 10.5%. "Nearly 20%" is fair, and 1.88× is "almost double".
- Optional tightening, not required: "...compounded at 19.7% a year, almost double the S&P 500's 10.5% with dividends."

**L4 — FIX.** Berkshire dates the overall gain from 1964, not from the end of 1964: its 1965 year ended 30 Sep 1965. The dollar figures themselves are correct.
- Corrected wording: "One hundred dollars in Berkshire in 1964 would have grown to about 6.1 million dollars by the end of 2025. The same in the S&P 500, with dividends: about 46,000."

**L5 — PASS.** "He handed the CEO job to Greg Abel at the start of 2026, and pledged to give nearly all of his fortune to philanthropy."
- Abel became CEO on 1 Jan 2026.
- ABC reports the pledge to give away 99% of his fortune. Berkshire's 16 Nov 2026 release adds: "All my Berkshire shares will be donated to the four foundations".

**L6 — PASS.** "His simplest rule, written in 2008: Be fearful when others are greedy, and be greedy when others are fearful."
- The quote is verbatim from the Oct 2008 NYT op-ed. Buffett himself called it "a simple rule", so "simplest rule" is acceptable framing.
- Optional, closer to the source: "In his own words, a simple rule, written in 2008: ..."

**L7 — PASS (conditional).** "This is Verified Markets. Every number, checked."
- The tagline is only true once the L4 fix and the on-screen fixes below are applied.
- Tone is respectful.

## On-screen text verdicts

**1. "WARREN BUFFETT · 1930 – 2026" / "Berkshire Hathaway confirmed his death on Tuesday, Dec 1" — PASS.** Born 30 Aug 1930 (ABC, The National). Berkshire's release is dated Tuesday 1 Dec 2026.

**2. "1965 · a struggling textile maker → Berkshire Hathaway" — PASS.** Optional, clearer: "1965 · takes control of Berkshire, a struggling textile maker". The current wording could be misread as the company being renamed.

**3. "BERKSHIRE ~20% a year" vs "S&P 500 10.5% a year" (1965–2025...) — FIX.** On a "every number checked" card, show the exact published figure rather than a rounded "~20%".
- Corrected: "BERKSHIRE 19.7% a year" vs "S&P 500 10.5% a year (with dividends)". Source line: "1965–2025, compounded annually · Berkshire 2025 annual report".

**4. "$100 → $6.1 MILLION" (Berkshire, end-1964 to end-2025) vs "$100 → $46,161" (S&P 500 incl. dividends) — FIX.** The dollar amounts are verified; the base period label is wrong.
- Corrected: "$100 → $6.1 MILLION (Berkshire, 1964 to end-2025)" vs "$100 → $46,161 (S&P 500 incl. dividends)".
- Optional: put "≈ $46,000" on screen so it matches the spoken "about 46,000"; $46,161 is also correct.

**5. "CEO since Jan 2026: Greg Abel" / "Pledged nearly all his fortune to philanthropy" — PASS.**

**6. Quote card, "Be fearful when others are greedy, and be greedy when others are fearful." — The New York Times, Oct. 2008 ("Buy American. I Am.") — PASS.** The wording, the outlet, the month and the title are all correct.
- Optional, more precise: "— Warren Buffett, 'Buy American. I Am.', The New York Times, Oct. 16, 2008".

## Tone
- The script says nothing about cause of death, health or place, and makes no market predictions about BRK after his death. Good.
- There is no disrespectful or overstated language.
- Do not add a cause of death, or anything like "shares fell on the news", unless it is separately verified.

## Note on the writer's sources
- C1–C9 hold up in substance.
- C5's "19.8% (Morningstar)" should not be used. Berkshire's own figure is 19.7%.
- Using the Wikipedia infobox (C2) as the sole source for the birth date is weak. It is now backed by ABC and The National.

## VERDICT: NOT APPROVED
It becomes APPROVED once the L4 wording and on-screen items 3 and 4 are changed exactly as given above. Every other line passes.

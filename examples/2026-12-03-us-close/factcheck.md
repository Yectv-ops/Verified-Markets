# Independent fact-check — 2026-12-03 US close

Checked 2026-12-03 ~17:00 ET with my own searches and data pulls; I did not see the producer's research.

## Data pulled independently
- FRED DJIA (closes): 11/19 49,097.06 · 11/20 48,147.33 · 11/23 49,595.31 · 11/24 50,018.70 · 11/25 50,182.95 · 11/26 "." (Thanksgiving, no data, skip) · 11/27 50,774.94 · 11/30 50,823.73 · 12/01 50,935.33 · 12/02 51,257.32. Seven straight up closes, 11/23 to 12/02.
- FRED SP500 12/02 7,401.26; NASDAQCOM 12/02 24,689.01.
- Yahoo Finance chart data (exchange closes, 12/02 → 12/03):
  - ^DJI 51,257.32 → 51,156.87 = −0.196%
  - ^GSPC 7,401.26 → 7,405.98 = +0.064%
  - ^IXIC 24,689.01 → 24,773.02 = +0.340%
  - PANW 404.58 → 461.91 = +14.17%
  - ZS 264.94 → 302.75 = +14.27%
  - CRWD 239.25 → 271.62 = +13.53%
  - MSTR 83.97 → 70.96 = −15.49%
  - NVDA 151.72 → 150.57 = −0.76%
  - CRM 192.37 → 182.88 = −4.93%
  - BTC-USD 12/03 ≈ 53,515
- Percentages recomputed in Python.

## Sources
- Kiplinger, "Dow Snaps Win Streak as Salesforce, Nvidia Drop": https://www.kiplinger.com/investing/stocks/dow-snaps-winning-streak-as-salesforce-nvidia-tumble-stock-market-today. Dow −0.2% at 51,156, "snapping a seven-day winning streak"; S&P +0.06% at 7,405; Nasdaq +0.3% at 24,773; PANW +14.2%, ZS +14.3%; bitcoin at its lowest price in two years (~$52,109); NVDA −0.8% after Huang testified before the Senate Banking Committee; CRM −4.9% on Q4 guidance that fell short; CME FedWatch puts the odds of a quarter-point hike next week at 96%.
- Yahoo Finance live blog, Dec 3: https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-3-dow-sp-500-nasdaq-crypto-encryption-nvidia-ceo-jensen-huang-173424234.html. Bitcoin at its "lowest price level since August 2024"; Strategy down about 15%; Huang's Senate hearing; Salesforce Q4 revenue guidance of $12.14B–$12.29B, below the $12.34B consensus.
- Yahoo Finance, "Strategy sinks 14% as bitcoin plunges": https://finance.yahoo.com/markets/crypto/articles/strategy-sinks-14-bitcoin-plunges-152454474.html. Intraday story; bitcoin at a "two-year low".
- Yahoo Finance, "Cybersecurity stocks surge after warning over AI threats to encryption": https://finance.yahoo.com/technology/ai/articles/cybersecurity-stocks-surge-warning-over-174900540.html. The NSA advisory came out Dec 2. A joint NSA/ONCD/CISA statement says AI advances "did not yet present an immediate and widespread threat".
- Reuters (Raphael Satter, Dec 2), republished by The Star: https://www.thestar.com.my/tech/tech-news/2026/12/03/nsa-says-recent-discoveries-by-ai-firms-pose-039significant-threat039-to-encryption. NSA: "recent discoveries" by AI firms present "a significant threat to cryptographic systems protecting sensitive information". The joint statement calls the threat not immediate and widespread.
- FinanceFeeds (intraday, CRWD ~+13%): https://financefeeds.com/crowdstrike-stock-surges-13-as-nsa-encryption-warning-lifts-cloudflare-palo-alto/
- Forbes, bitcoin plunge on the encryption warnings: https://www.forbes.com/sites/siladityaray/2026/12/03/bitcoin-plummets-more-than-10-as-tech-giants-and-nsa-issue-encryption-warnings/
- ABC News, Dec 3: https://abcnews.com/Business/jobs-report-provide-snapshot-hiring-fed-weighs-interest/story?id=138596982. CME FedWatch: quarter-point hike 91.5%, half-point 8.5%.
- FRED API (DJIA, SP500, NASDAQCOM).

## Spoken lines
- **L1 PASS.** FRED shows seven straight Dow gains (11/23–12/02) and a down close on 12/03. Kiplinger says the same. The Dow fell while the S&P 500 and Nasdaq rose, so "Wall Street split" is accurate.
- **L2 PASS.** −0.196% → −0.2%; +0.064% → +0.06%; +0.340% → +0.3%. Matches Kiplinger.
- **L3 FIX.** The NSA did not say AI "could find weaknesses". Per Reuters, it said recent discoveries by AI companies pose "a significant threat" to some cryptographic systems now in use. The joint statement adds that the threat is not immediate and widespread. Replacement: **"The big winners were cybersecurity stocks, after the NSA warned that new AI discoveries threaten some of today's encryption."**
- **L4 PASS.** PANW +14.17%, ZS +14.27% ("about 14%"); CRWD +13.53% ("more than 13%"). Kiplinger has 14.2% and 14.3%.
- **L5 PASS.** Bitcoin hit its lowest since August 2024 (Yahoo), a two-year low (Kiplinger, Yahoo). Kiplinger and Forbes tie the drop to the encryption fears. MSTR −15.49% ("about 15%"). Optional: "more than two-year low" would be slightly more precise, but "lowest level in two years" is what the outlets say.
- **L6 PASS.** NVDA −0.76% ("slipped") while Huang testified before the Senate Banking Committee (Kiplinger, Yahoo). CRM −4.93% after Q4 guidance below consensus, including revenue (Yahoo, Kiplinger).
- **L7 PASS.** CME FedWatch puts a quarter-point hike at the Dec 8–9 meeting at 96% (Kiplinger) or 91.5% (ABC). "Very likely" is fair. This is a description of what traders expect, not advice.
- **L8 PASS.**

## On-screen text
- **S1 PASS.** The FRED DJIA closes are correct. 12/03 close 51,156.87, so "≈51,160" and "−0.2%" are right. Make sure the chart skips Nov 26 (Thanksgiving, "."); do not fill it in.
- **S2 PASS.**
- **S3 FIX.** It must match the new L3. Replacement: **"NSA: new AI discoveries / threaten some of today's / encryption"**
- **S4 PASS.**
- **S5 PASS.**
- **S6 PASS.** "Nvidia: CEO before Senate" / "Salesforce: weak Q4 forecast" are supported. Salesforce's Q4 is fiscal Q4 2027; the label is fine.
- **S7 PASS.**

## Investment advice check
No buy/sell/hold calls, price targets or "you should" anywhere. Keep "Not financial advice." on the end card and in the description.

VERDICT: APPROVED

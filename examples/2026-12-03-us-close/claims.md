# 2026-12-03 — Daily US close (Thursday, Dec 3, 2026)

## Script (spoken)
L1: The Dow's seven-day winning streak is over, as Wall Street split on Thursday.
L2: The Dow fell 0.2%, while the S&P 500 edged up 0.06% and the Nasdaq rose 0.3%.
L3: The big winners were cybersecurity stocks, after the NSA warned that AI could find weaknesses in today's encryption.
L4: Palo Alto Networks and Zscaler each jumped about 14%, and CrowdStrike gained more than 13%.
L5: The same fears hit crypto: Bitcoin fell to its lowest level in two years, and Strategy sank about 15%.
L6: Nvidia slipped as its CEO faced senators, and Salesforce fell after a weak revenue forecast.
L7: Next week, traders see a quarter-point Fed rate hike as very likely.
L8: This is Verified Markets. Every number, checked.

## On-screen text
- Seg L1: chart card "DOW JONES INDUSTRIAL AVERAGE · daily close", values Nov 20 → Dec 3 (FRED DJIA + Dec 3 close ≈51,160), close "≈51,160", change "−0.2%", labels Nov 20 … Dec 3. Source line: "Data: FRED (S&P Dow Jones Indices) · Reuters · Kiplinger"
- Seg L2: quotes rows: DOW JONES −0.2%; S&P 500 +0.06%; NASDAQ COMPOSITE +0.3%. Source: "Sources: Reuters · Kiplinger"
- Seg L3: text kicker "THE TRIGGER", lines "NSA: AI could find", "weaknesses in today's", "encryption". Source: "Sources: Yahoo Finance · StockTitan · Kiplinger"
- Seg L4: quotes rows: PALO ALTO NETWORKS about +14%; ZSCALER about +14%; CROWDSTRIKE +13%+ ("more than +13%"). Source: "Sources: Kiplinger · StockTitan · Rolling Out"
- Seg L5: quotes rows: BITCOIN "2-year low"; STRATEGY (MSTR) "about −15%". Source: "Sources: Reuters · Kiplinger · StockTitan · Yahoo Finance"
- Seg L6: text kicker "ALSO LOWER", lines "Nvidia: CEO before Senate", "Salesforce: weak Q4 forecast". Source: "Sources: Reuters · Kiplinger"
- Seg L7: text kicker "FED · NEXT WEEK", lines "Quarter-point rate hike", "seen as very likely". Source: "Sources: Reuters · Kiplinger"
- End card.

## Claims
C1 Dow ended a seven-day winning streak on Dec 3.
 - FRED DJIA: up closes Nov 23, 24, 25, 27, 30, Dec 1, Dec 2 (7 sessions; Nov 20 was down) — computed in Python from https://fred.stlouisfed.org/series/DJIA
 - Kiplinger: "ended the day down 0.2% at 51,156 — snapping its seven-day winning streak" https://www.kiplinger.com/investing/stocks/dow-snaps-winning-streak-as-salesforce-nvidia-tumble-stock-market-today
 - Reuters (via The Standard): Dow fell 96.79 points, or 0.19%, to 51,160.53 (preliminary) https://thestandard.com.hk/finance/article/350427/Wall-Street-ends-mixed-after-US-senators-grill-Nvidia-CEO
C2 Dow −0.2%: Reuters −0.19% (51,160.53); Kiplinger −0.2% (51,156). Python: 51257.32−96.79 = 51160.53 (−0.189% vs FRED Dec 2 close 51,257.32).
C3 S&P 500 +0.06%: Reuters +4.44 pts, +0.06%, 7,405.70; Kiplinger +0.06% at 7,405. Python: 7401.26+4.44=7405.70, +0.060%.
C4 Nasdaq Composite +0.3%: Reuters +83.96 pts, +0.34%, 24,772.97; Kiplinger +0.3% at 24,773. Python check +0.340%.
C5 Cybersecurity stocks rose on encryption worries after NSA warning: Reuters "cybersecurity shares rose due to worries about encryption"; Yahoo Finance live: "the US National Security Agency warned government agencies and private-sector firms that they should upgrade their encryption technology amid concerns that artificial intelligence would be able to find weaknesses in cryptography" https://finance.yahoo.com/markets/live/stock-market-today-thursday-december-3-dow-sp-500-nasdaq-crypto-encryption-nvidia-ceo-jensen-huang-173424234.html ; StockTitan: "a day after the National Security Agency urged a faster move to post-quantum cryptography" https://stocktitan.net/articles/stock-market-today-live-december-3-2026
C6 Palo Alto Networks about +14%: Kiplinger +14.2%; StockTitan +14.17% at close.
C7 Zscaler about +14%: Kiplinger +14.3%; StockTitan +14.27% at close.
C8 CrowdStrike more than +13%: StockTitan +13.53% at close; Rolling Out "CrowdStrike soars 13%" https://rollingout.com/2026/12/03/crowdstrike-stock-surges-nsa-zscaler/ ; Reuters: PANW, CRWD, ZS "all surged".
C9 Bitcoin fell to lowest level in two years: Reuters "bitcoin tumbled to its lowest level in two years"; Kiplinger "sent bitcoin tumbling to its lowest price in two years".
C10 Strategy (MSTR) sank about 15%: StockTitan −15.49% at close; Yahoo Finance live "Strategy sank 15%"; Reuters "Strategy ... dropping".
C11 Nvidia slipped as CEO faced senators: Reuters "Nvidia dipped after CEO Jensen Huang faced his first public congressional hearing"; Kiplinger Nvidia closed −0.8% after Huang's Senate testimony.
C12 Salesforce fell after weak forecast: Reuters "Salesforce fell after ... forecast fourth-quarter revenue below estimates"; Kiplinger CRM −4.9%, Q4 guidance fell short.
C13 Traders see a quarter-point Fed hike next week as very likely: Reuters "Traders have largely priced in a quarter-point rate raise by the US Federal Reserve for next week"; Kiplinger "96% probability the Fed raises interest rates by a quarter-percentage point next week".

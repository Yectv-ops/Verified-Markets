# Independent fact-check: 2026-12-03-bitcoin-quantum
Checker: independent agent (did not see the writer's research). Checked Thu 3 Dec 2026, 11:50–12:10 UTC (06:50–07:10 ET).

## Live data pulled by checker (CoinGecko API, simple/price + market_chart 365d daily)
- Bitcoin: $52,753, 24h change −12.00%, last_updated 11:50:24 UTC (06:50 ET). An earlier market_chart point read $52,802 at 11:49:50 UTC.
- Ether: $1,525.09, 24h change −9.22%, last_updated 11:50 UTC.
- BTC daily points at 00:00 UTC: Nov 27 60,510 · Nov 28 59,872 · Nov 29 59,331 · Nov 30 59,963 · Dec 1 59,552 · Dec 2 59,633 · Dec 3 58,890. These match the chart card exactly.
- Lowest BTC daily point in the previous 365 days: $58,566 (Jul 1 2026). Today's price is below every daily point in that year.

## Spoken lines

**L1** "Bitcoin just plunged more than 11% in 24 hours, below 53,000 dollars, its lowest level since 2024." — **PASS**
- CoinGecko: −12.0% in 24h at $52,753. "More than 11%" and "below $53,000" are both true and conservative.
- "Lowest since 2024": the outlets agree on the year but not the month. Bloomberg says "lowest since August 2024" and calls it a two-year low. TRT World/Anadolu says September 2024. The National says February 2024. CoinDesk's live blog links a headline saying "lowest since 2024". CoinDesk's main story says "lowest in eight months", but that is contradicted by CoinGecko's 365-day data (no daily point below $58.5k) and by the other outlets. "Since 2024", with no month, is the safe common wording.
- Sources: CoinGecko API; https://news.bloomberglaw.com/securities-law/bitcoin-hits-two-year-low-on-ai-cryptography-security-fears ; https://www.trtworld.com/article/dae7e691de8d ; https://www.thenationalnews.com/future/technology/2026/12/03/bitcoin-hits-34-month-low-after-ai-encryption-call/ ; https://www.coindesk.com/markets/2026/12/03/live-updates-bitcoin-nosedives-below-usd53-000-as-quantum-fears-grip-crypto

**L2** "The trigger: late Wednesday, tech giants including Google, Microsoft, Apple, OpenAI and Anthropic urged organizations to switch to quantum-resistant encryption as soon as possible." — **PASS**
- Primary source: Anthropic's joint statement is dated Dec 2, 2026. Signatories are Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. It backs US guidance for organizations to adopt the NIST post-quantum standards and "accelerate the migration as soon as possible."
- Timing: the agency statement came out about 4:30 pm ET Wednesday (Breaking Defense). The industry statement followed "hours later" (CoinDesk), and The National calls it a "late-night message on Wednesday". "Late Wednesday" is supported.
- "The trigger": Bloomberg, CoinDesk and Decrypt all tie the drop to this statement.
- Sources: https://www.anthropic.com/news/joint-statement-post-quantum-cryptography ; https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance ; https://www.trtworld.com/article/dae7e691de8d ; https://www.coindesk.com/markets/2026/12/03/u-s-government-urges-faster-move-to-quantum-resistant-encryption-bitcoin-crashes-to-usd52-000 ; https://decrypt.co/384455/bitcoin-plunges-double-digits-as-big-tech-urges-switch-to-post-quantum-cryptography

**L3** "The NSA says AI companies privately disclosed findings affecting some of the cryptography in use today. Bitcoin's signatures rely on elliptic-curve cryptography." — **FIX**
- The NSA's own wording is that the companies engaged with the government to "responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use" (Breaking Defense, The Record). "Privately" is CoinDesk's paraphrase, not the NSA's word.
- Neither the government nor the companies said which cryptography is affected (The Record, CoinDesk). Putting the two sentences side by side implies that Bitcoin's elliptic-curve cryptography is among the affected systems, and that is unverified. We need to say the systems were not named.
- Elliptic-curve signatures (ECDSA/Schnorr over secp256k1) are confirmed by BIP-340 and Mastering Bitcoin, ch. 8.
- **Replacement:** "The NSA says AI companies disclosed findings affecting some cryptography in use today, without naming which. Bitcoin's signatures rely on elliptic-curve cryptography."
- Sources: https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/ ; https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance ; https://raw.githubusercontent.com/bitcoin/bips/master/bip-0340.mediawiki ; https://www.Github.com/bitcoinbook/bitcoinbook/blob/develop/ch08_signatures.adoc

**L4** "But US agencies say the findings do not present an immediate and widespread threat." — **PASS**
- The joint statement from the NSA, CISA and the White House Office of the National Cyber Director (ONCD) on Dec 2 says the advances "do not present an immediate and widespread threat to that cryptography."
- Sources: https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance ; https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/ ; https://www.coindesk.com/markets/2026/12/03/u-s-government-urges-faster-move-to-quantum-resistant-encryption-bitcoin-crashes-to-usd52-000

**L5** "Ether fell about 9%, and more than 1 billion dollars in bullish crypto bets were wiped out, according to CoinGlass." — **PASS**
- Ether: CoinGecko −9.2% in 24h. Bloomberg says "more than 9%", and CoinDesk's ticker showed −9.18%.
- Liquidations: Bloomberg reports "More than a billion dollars in bullish crypto bets were wiped out in a four-hour period, according to CoinGlass." CoinDesk, citing CoinGlass, reports more than $1.4 billion liquidated in 24h, about 9 in 10 of them bullish. Blockonomi/CryptoSlate, citing CoinGlass, report about $1.76 billion with $1.61 billion in longs. "More than $1 billion bullish" is the conservative floor of all three.
- Sources: CoinGecko API; https://news.bloomberglaw.com/securities-law/bitcoin-hits-two-year-low-on-ai-cryptography-security-fears ; https://www.coindesk.com/markets/2026/12/03/live-updates-bitcoin-nosedives-below-usd53-000-as-quantum-fears-grip-crypto ; https://blockonomi.com/bitcoin-price-falls-below-53000-as-crypto-liquidations-exceed-1-7-billion/

**L6** "This is Verified Markets. Every number, checked." — **PASS**

## On-screen text

**Hook card** "BITCOIN −11.9% IN 24 HOURS" / "Below $53,000 · lowest since 2024" (as of 6:48 a.m. ET, Dec 3) — **FIX**
- The card pairs $52,753 (elsewhere on screen) with −11.9%. CoinGecko returned $52,753 together with −12.0%, at 06:50 ET. Every price/% pair on screen should come from a single CoinGecko snapshot.
- **Replacement:** "BITCOIN −12% IN 24 HOURS" / "Below $53,000 · lowest since 2024", with timestamp "as of 6:50 a.m. ET, Dec 3 (CoinGecko)".
- Option B: keep −11.9%, but then the price everywhere on screen must be $52,801 and the timestamp 6:49 a.m. ET (the writer's own snapshot). Do not mix the two snapshots.

**Chart card** "BITCOIN, USD (CoinGecko)": daily values Nov 27–Dec 3 — **PASS**. "Now 52,753 (6:48 a.m. ET)", close "$52,753", change "−11.9% (24h)" — **FIX**
- **Replacement:** "Now 52,753 (6:50 a.m. ET)", close "$52,753", change "−12.0% (24h)".
- The −12.0% is CoinGecko's rolling 24h change, not the change from the Dec 3 00:00 UTC point (that would be −10.4%). The label "(24h)" must stay.

**Text card "THE TRIGGER"** "Google, Microsoft, Apple," / "OpenAI, Anthropic & others:" / "switch to post-quantum" / "encryption ASAP" — **PASS**. Matches the primary joint statement ("as soon as possible").

**Text card "NSA · CISA · ONCD"** "AI firms disclosed findings" / "affecting some cryptography" / "Not an \"immediate and" / "widespread threat\"" — **PASS**. The quoted words are verbatim. Optional: add a line "(systems not named)" to match the L3 fix.

**Quotes card** "ETHER −9.1% (24h)" — **FIX** to "ETHER −9.2% (24h)" (CoinGecko, same 6:50 a.m. ET snapshot). "LIQUIDATIONS >$1 billion (CoinGlass)" — **PASS**. Optional, and clearer: "BULLISH BETS LIQUIDATED >$1 billion (CoinGlass)".

**End card** — **PASS**, provided it says "Not financial advice."

## Other checks
- Investment advice: none. No buy/sell/hold calls, targets or "you should". PASS.
- Exaggeration: with the L3 fix, the script does not say Bitcoin is broken or hacked, and L4 gives the agencies' "not immediate and widespread" caveat. "Plunged" is fair for a −12% day. PASS.
- Time-stamped prices: acceptable, as long as the timestamp stays on screen and the description says prices are as of 6:50 a.m. ET (CoinGecko). Prices are volatile. If publishing is delayed past about 09:00 ET, or BTC moves back above $53,000 before publishing, re-pull CoinGecko and re-check L1 ("below 53,000", "more than 11%") and both cards.
- Description must include "Data: CoinGecko" and "Not financial advice."

VERDICT: APPROVED

## Writer addendum (applied after APPROVED, 07:01 ET)
- Fresh CoinGecko snapshot used for all on-screen numbers: BTC $52,453, −12.5% (24h), ETH −9.5% (24h), as of 7:00 a.m. ET (one snapshot, not mixed).
- L5 "about 9%" → "more than 9%" (ETH −9.5%; Bloomberg "more than 9%").
- L3 fix applied verbatim.

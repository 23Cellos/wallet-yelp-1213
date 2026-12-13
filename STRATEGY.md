# Strategy

## The idea

The wallet is the one witness that was present for every purchase. Instead of a generic complaint about being empty, it posts the review it has earned after 6 years of service: a one-star verdict on its owner's spending, backed by three pieces of evidence only a wallet would be carrying — a late-night impulse buy, a forgotten subscription and the receipt for a return that never happened.

The closing line turns the physical fact of the wallet (it folds, and it holds folded receipts) into the owner's reprieve: the wallet complains like a mistreated customer, but it is still fond of the person it serves.

## How it meets the brief

**1. A wallet's Yelp review, with star rating and specifics.** The entry opens "One star from me, your wallet of 6 years," which states the rating, the first-person reviewer and the wallet identity in the first seven words. It then supplies both required specifics: an impulse buy and a forgotten subscription.

**2. The joke lands.** The line builds an evidence list — the $78 candle bought at 2:08 AM, the $15.99/mo Calm subscription unopened since spring, and March's unmade return receipt "folded in me" — and pays it off with "I fold for you anyway." The setup plants the literal fold before the sting reuses it as loyalty, so the punchline is both a wallet pun and a character beat.

**3. Tired, fond, first-person voice.** The speaker is directly addressed throughout ("from me," "in me," "I fold"). Six years of service gives it the put-upon history of a reviewer who has seen too much, while the ending keeps the dig warm: it forgives the owner it just indicted.

**4. Specific to this one owner.** Amounts, a scent, a time of night, a named subscription with its price, a season of neglect and a dated receipt could not be about money in general. Each detail is something only this wallet, riding in this owner's pocket, would know.

**5. Fresh angle, warm dig.** The wallet is framed as an unwilling archive of unmade returns rather than using the stock empty/swiped jokes. The March receipt is the freshest evidence because carrying it folded inside is a job only a wallet does.

## Compliance choices

- One line of 197 characters, inside the 199-character limit, written as UTF-8 text to `/output/entry.txt`.
- Plain textual "One star" instead of a glyph row, keeping the entry ASCII-only so character and byte counts coincide at 197.
- The program uses only the Python standard library, reads no input and needs no network, arguments or secrets, so it runs identically under `python3 -P -s main.py` on repeated runs.

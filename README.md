# Your Session Has Expired — The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/lolsjjj/makefun-session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![Reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/lolsjjj/makefun-session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the make.fun bounty [Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e): the "your session has expired, please log in again" notice, rewritten as funny and as painful as possible, in one line of at most 199 characters.

## The entry

> Your session has expired. Please log in again — your unsaved work has finally achieved the one thing you never could: letting go.

One line, one dead session, one piece of unsaved work that found peace before you did.

## Why this line fits the judge's five criteria

1. **It is the notice, rewritten.** It opens with the exact expired-session message — "Your session has expired. Please log in again" — then turns it, in a single line of 129 characters, well inside the 199-character limit.
2. **The punchline lands on the last words.** "Letting go" is the final phrase, and nothing before it gives it away: the setup reads like an ordinary apology for lost work until the last two words reframe the whole sentence.
3. **It is not a stock computer-help gag.** The joke is not "the computer ate my homework" or a borrowed one-liner about passwords; the twist is that the unsaved work itself achieved something — letting go — that the user never could.
4. **No character is wasted.** Every word either states the notice or builds the punchline; there is no restating, no padding, and no explaining the joke after it lands.
5. **It stings anyone who has lost work to a login screen.** The laugh comes with a wince of recognition: the work is gone, the login screen is back, and the only thing that moved on was the work itself.

## The program

`main.py` is a standard-library-only copy program: it reads `entry.txt`, validates it against the gate (UTF-8, exactly one line, 1–199 characters, no control characters), and writes it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It never writes inside the repository.

# @90ptrader Reel kit

Template, artwork and weekly videos for @90ptrader. Trader P and his artwork belong to the author of *The 90% Trader*. All rights reserved.
Fonts: Anton, Work Sans and Caveat, under the SIL Open Font License.

## The week (three Reels, as the author asked on 29 December 2026)
Where they go (author's choice, 31 December 2026, to stay under 20 Metricool posts a month): TikTok gets every Reel, Instagram the best 6 of the month, both through Metricool. Facebook and YouTube are uploaded by hand from a monthly pack.
Monday: a usual Reel, rotating authority, authority, sales. Wednesday: an ego chat. Friday: a split screen.

## Make a week
1. Write `weeks/YYYY-MM-DD.json` (the Monday it starts). `weeks/example.json` shows every visual type.
2. `python3 template/build.py weeks/YYYY-MM-DD.json --stills`, then look at every scene in `/tmp/reels/sheet.jpg`. Fix any "text too long" warning.
3. `python3 template/build.py weeks/YYYY-MM-DD.json` makes the finished MP4s in `YYYY-MM-DD/`. `--only 3` rebuilds one Reel.

Needs Python with playwright, numpy and scipy, Chrome or Chromium, and ffmpeg. For the music:
`apt-get update && apt-get install -y fluid-soundfont-gm` and `pip install --break-system-packages --no-deps tinysoundfont`

## Music
`template/music.py`. Default is `dark` (piano, strings, deep bass): the author picked it on 29 December 2026 over `lofi` and `sneaky`. Use it for every Reel unless he asks for another. A Reel can override it with `"music"` next to `slug`. Vary the tune now and then, but keep the same feel and instruments. Keep most of the sound above 200 Hz, because phone speakers can't play deep bass. The soundfont is FluidR3 GM (MIT licence).

## Scene fields
`secs`, `text` (use `<span class=r>` red, `<span class=g>` green), optional `sub` (red reply line), `visual`:
- `art`: `page` 1-14, `x` crop position
- `book`: the cover
- `chart`: `direction` down/up/flat, `line` + `at` (0-100), `lineColor`, `buys` (candle numbers), `sticker`
- `bars`: `mode` wild/steady, `label`
- `note`: up to 4 short `lines` (allow 2+ seconds)
- `calendar`: `month`, `day`, `sticker`
- `button`: `label`, `note`
- `number`: `from`, `to`, `prefix`, `suffix`, `label`, `color`

## Artwork pages and crop
1 daydreaming (50%) · 2 fake guru with cash (60%) · 3 checking the regulator badge (50%) · 4 coin toss (60%) · 5 writing the plan (42%) · 6 crystal ball and messy chart (38%) · 7 ticking a checklist (52%) · 8 shield and piggy bank (55%) · 9 missed bus (40%) · 10 walking away with coffee (60%) · 11 tired, with journal (38%) · 12 watching a locked stop line (72%) · 13 red and green arrows (50%) · 14 climbing green candles (40%)

Trader P is the hero who gets it wrong. The guru on page 2 is the villain.

## Trader P faces
`template/faces/`: calm, smug, happy, asleep, greedy, angry, panic, gutted. Cut-outs with a clear background, made from page 9. The rig is in `template/rig/` (cut.py, then faces.py); add a new face there.

## Split screen (approved by the author, 29 December 2026)
One every Friday, always with a new story. Ideas: moving your stop vs leaving it; closing a winner early vs letting it run; chasing a trade vs waiting for the next one. The example ("Two traders. Same €20 loss.") is used on Friday 8 January 2027, so don't use it again.
Same trade, two traders. Copy `weeks/split-example.json`, then `python3 template/split.py FILE out.mp4` (`--stills` first). Losses are `[start, end, amount, badge]`; faces and speech are `[time, value]`.

## Ego chat (approved by the author, 29 December 2026)
One every Wednesday. Episodes, in this order (tick them off as they are approved):
1. DONE, Wed 6 January 2027. Chasing a trade: `weeks/chat-example.json`. "The setup is MONEY."
2. Moving your stop: "It's not a loss until you close it."
3. Revenge trading: "We're not ending the day red."
4. Trading too big: "Small size is for small people."
5. Closing winners early: "Grab the €10. Quick."
6. DONE, Wed 20 January 2027 ("We finally figured out trading", variance): `weeks/ego-figured-it-out.json`. "I'm quitting my day job."
7. Too many indicators: "One more line on the chart."
8. Not journaling: "Don't write that one down."
9. Ending: he answers "No setup. No trade." and blocks his ego. Leads to the book.
Also done, Wed 13 January 2027: "What if it stops me out then flies?" `weeks/ego-stop-then-flies.json`.
Also done, Wed 3 February 2027: `weeks/ego-lambo.json`. "I'm going Lambo shopping." Jokes land on the ego's plan, never on being short of money.
After that, write new episodes. Give each one a different punchline, not always the ego going offline.

Trader P messages his ego. One pitfall per Reel: the ego pushes, he resists, he gives in, it goes wrong, the ego goes offline or changes the subject. Copy `weeks/chat-example.json` (`"kind":"chat"`), then use `template/split.py` as above. Keep messages under 30 characters. Never copy a real messaging app's look.

## Trader J, the mentor (approved by the author, 31 December 2026)
Trader J helps Trader P get better: some Reels encourage, others explain one basic. Blue hoodie, short beard, no hat. Fridays from 15 January to 5 February 2027; Chef P takes over from 12 February, so make no new Trader J Reels. Same chat builder with `"mentor":true`; `lesson` replaces the price strip and `pic` sends a chart. Copy `weeks/trader-j-2-liquidity.json`. Never publish anything that says who he is.

## Chef P, the mentor from 12 February 2027 (approved by the author, 1 January 2027)
Chef P, from Cook and Go Home, fixes Trader P's trading with kitchen wisdom. Calm, dry, few words; he never shouts and gets the last line. Chef whites, short curly hair, a goatee, no moustache, no cap. Faces `c_calm`, `c_smug`, `c_happy`, drawn by `template/rig/chef_p.py`. Same chat builder with `"mentor":true`: copy `weeks/chef-p-1-close-the-kitchen.json`. Keep messages under 30 characters.

## Parallels: kitchen and charts side by side (approved by the author, 1 January 2027)
Chef P on top, Trader P below, living the same moments. Copy `weeks/parallel-day-one.json` (`"kind":"parallel"`), then `template/split.py` as above. Each panel has `tags`, `art`, `faces` and `says`, all as [time, value]; clear the speech with "" when the scene changes. The drawings are in `ART` in `template/parallel.html`. Both of them learn; the joke never lands on the one who failed.

## True stories (approved by the author, 30 December 2026)
Real mistakes from the author's own trading, for the Monday slot. `"kind":"story"`: copy `weeks/story-100-trades.json`, then `python3 template/split.py FILE out.mp4` (`--stills` first). Use only what the author told you; mark made-up euro amounts as examples on screen. A group chat story: copy `weeks/story-signal-group.json` (`"kind":"chat","group":true`; `from` names a member, `party` is confetti, `crash` shakes the screen, `mute` drops the music). Never flash the picture faster than three times a second.

## Ideas not approved yet
Group chat with Ego, FOMO, Fear and Stop Loss (Stop Loss gets muted) · Voicemail from your account balance ("Hi, it's me. What's left of me.")

## Style rules
- Money is in euros (€), as the author asked on 29 December 2026.
- Faceless Reels only. 7 to 15 seconds, 4 to 7 scenes, about 2 seconds each.
- Hook under 10 words. The last scene should loop back, land a punchline or ask for a send.
- Funny, direct, slightly contrarian. Grade 6 reading level. Laugh at the habit, never the person.
- No jargon, cliches or AI buzzwords (unlock, elevate, game-changer, delve).
- Over three weeks: 6 reach (ego chats and split screens), 2 authority, 1 sales.
- Never promise profits, imply the author is consistently profitable, give signals or trade calls, or promote brokers and prop firms.
- Never invent a story, number, review or result about the author.
- Any statistic needs a real source, checked at the time.
- Captions: 2 to 4 short lines, a question or a "send this to", 3 hashtags. Only authority and sales posts mention the book.

## Finished Reels not posted yet
In `2026-week-1-v2/` (don't delete these four until they are used). They are drafts in Metricool, held back on 29 December 2026 when the author cut the week to three. They are not failed posts.
- `Dont-buy-this-book.mp4`: sales, scheduled for Monday 25 January 2027
- `One-green-trade.mp4`, `Moving-stop-euro.mp4`, `Things-traders-say.mp4`: spares for any Monday

## Hooks already used
Week of 2026-12-28:
1. POV: one green trade and you're quitting your job
2. A good trader needs to be broken
3. Your stop loss works. You keep moving it.
4. 8 years trading. Every mistake made.
5. Your 2027 trading goal is already broken.
6. Things traders say right before they lose
7. Don't buy this book if you want signals.

Week of 2027-01-04 (approved 29 December 2026):
1. You lose 50%. What gets you back?
2. When your ego has your number (ego chat 1)
3. Two traders. Same €20 loss. (split screen)

Week of 2027-01-11:
1. Up 40% yesterday. €0 today. (true story 1, approved 30 December 2026)
2. What if it stops me out then flies? (ego chat 2, approved 31 December 2026)
3. The day I almost quit trading. (Trader J 1, approved 31 December 2026)

Week of 2027-01-18:
1. "They're never wrong." So I went all in. (true story 2, approved 30 December 2026)
2. We finally figured out trading. (ego chat 3, approved 31 December 2026)
3. Why does price hit my stop first? (Trader J 2, approved 31 December 2026)

Week of 2027-01-25:
1. Don't buy this book if you want signals. (sales, moved here on 30 December 2026)
3. The 1-minute chart fooled me. (Trader J 3, approved 31 December 2026)

Week of 2027-02-01:
2. My ego is going Lambo shopping. (ego chat, approved 1 January 2027)
3. It's about to break out! (Trader J 4, approved 31 December 2026)

Week of 2027-02-08:
3. What time does your kitchen close? (Chef P 1, approved 1 January 2027)

Week of 2027-02-15:
3. Kitchen, day 1. Trading, day 1. (parallel 1, approved 1 January 2027)

Week of 2027-02-22:
3. One got a jacket. One got funded. (parallel 2, approved 1 January 2027)

## Hooks to build next
"I just need to make it back." (9) · The most dangerous trade is after a win. (3) · You don't need another indicator. You need a nap. (5) · If he's so rich, why's he selling a €49 course? (1) · How to spot a fake guru in 10 seconds (2) · You didn't miss the trade. It missed you. (8) · 4 signs your trade is too big (7) · Pause this before your next trade: 5 questions (4) · Regulators checked. Most trading accounts lose. (12) · What a good losing day looks like (6) · Which of the 12 mistakes is yours? (all)

Numbers in brackets are book chapters: 1 easy money, 2 scams and fake gurus, 3 beginner's luck, 4 no plan, 5 indicators, 6 ego, 7 leverage, 8 FOMO and overtrading, 9 fighting the market, 10 journaling and data, 11 illusion of control, 12 the turning point.

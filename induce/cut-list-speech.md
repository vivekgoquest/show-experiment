# Speech check on the cut list

**1 of 63 clips is over the budget of 2 spoken words a second. It is over by 1 second: clip 30a needs 18 s, not 17 s. Total change: +1 s and +8 credits.**

- Take 1 (clip 11) is fine: 37 words in 25 s, or 1.48 words a second.
- The rule: words a second = spoken words ÷ planned seconds. Anything above 2.00 is over. "Needed" is the smallest whole number of seconds that brings it to 2.00 or below.
- Source: the morning cut list (kept on Vivek's Mac, outside the repo). New columns are the last two in `cut-list.csv`, next to this note. One other change since: the room picture for clips 11 to 15b is now room fix 3 (`places/s4-chowk-dining-fix3.jpg`, the fish taken out of the dish). No other cell was changed.

## The over take

| Clip | Spoken words | Now | Needed | Change | Credits now | Credits needed |
|---|---|---|---|---|---|---|
| 30a | 35 | 17 s (2.06 a second) | 18 s (1.94 a second) | +1 s | 136 | 144 |

## Total change

- Seconds: +1 (1,283 s becomes 1,284 s)
- Credits at 8 a second: +8 (10,264 becomes 10,272)
- A proposal, not yet decided: take the extra second from clip 30b, the next clip. At 14 s it would be 17 words in 14 s, or 1.21 a second, still under the limit. The episode total would stay at 1,283 s.

## Close to the limit (fine now, 1.90 or more)

If live Hindi fixes add words, these 10 clips go over first.

| Clip | Words | Seconds | Words a second |
|---|---|---|---|
| 03a | 46 | 23 | 2.00 |
| 40a | 28 | 14 | 2.00 |
| 42 | 57 | 29 | 1.97 |
| 23 | 55 | 28 | 1.96 |
| 13a | 31 | 16 | 1.94 |
| 06a | 42 | 22 | 1.91 |
| 12b | 38 | 20 | 1.90 |
| 18b | 38 | 20 | 1.90 |
| 41a | 57 | 30 | 1.90 |
| 45a | 38 | 20 | 1.90 |

## How the count was checked

Two separate methods agree on every row.

1. Python, using a formula: needed = words ÷ 2, rounded up. Result: 1 clip over, +1 s.
2. awk, a separate program, reading the original file on its own. It counts up one second at a time until the clip fits. Result: 63 clips, 1 over, +1 s, +8 credits, 0 mismatches with the Python file.
3. The awk program also confirmed that every original cell is unchanged, letter for letter, on all 65 lines.
4. On all 63 clips, the words per speaker add up to `spoken_words`.

The TOTAL row uses the same rule: 1,967 words in 1,283 s is 1.53 a second, so "ok". That is the episode average. It does not mean that every clip is ok.

# Write the Letter a Friend Needs After Their First Crypto Mistake

A program/v1 entry for the make.fun bounty of the same name. `main.py`
writes one short, warm letter to `/output/entry.txt` — no randomness, no
clock, no network, so every run produces the identical file.

## The entry

A letter to a friend who has just made their first crypto mistake. It
names the feeling first (that sick feeling in your stomach, staring at a
number you can't undo), then passes on exactly one honest lesson: the
money is gone, but the lesson is yours to keep — and next time, only put
in what you could watch disappear without it wrecking your week. It ends
by reframing the loss as tuition paid, not ruin, and leaves the friend
with a hand to hold: take a breath, step away, and figure out the next
move together.

## Why it works

- **It is a letter, not a lecture.** It speaks as someone who has been
  there ("I've had it too"), not as a market explainer.
- **One lesson, kept simple.** A single thing worth keeping, stated
  plainly, instead of a stack of tips.
- **Encouragement without flattery.** The mistake is treated as
  survivable and the friend as capable — steadier, and more willing to
  keep going.
- **Short and self-contained.** 572 characters, well under the 700
  character cap, with a clear turn from the sting of the mistake to
  calm and a way forward.

## Verify

```sh
python3 main.py
sha256sum /output/entry.txt   # 7e7ac94642c083f14163e83071c37498e79bcf01e822dbb67d6b123150a08828
```

Run it twice; the sha256 is identical both times.

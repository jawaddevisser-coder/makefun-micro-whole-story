# STRATEGY.md — One Line, One Whole Story

## The entry

> For forty years the lighthouse keeper lit the lamp every night; the one
> night he forgot, the ship that wrecked was bringing his son home.

137 characters, one line, one complete story.

## Why this line, against the judge's brief

The judge weighs, in order: (1) a whole tiny story — character, turn,
ending; (2) a turn — something changes between the first words and the
last; (3) an ending that lands — the final words close the story and make
the earlier words mean more; (4) economy — every word earns its place;
(5) a voice worth hearing.

1. **Whole story.** A named role (the lighthouse keeper), a forty-year
   routine, a single failure, and a consequence. Nothing is missing: who,
   what changed, and how it ends are all on the line.
2. **Turn.** The semicolon is the hinge. Forty years of "every night"
   flips to "the one night he forgot" — the change is the reason the line
   exists.
3. **Ending that lands.** "Was bringing his son home" reframes the whole
   line: the lamp was never abstract duty, it was the thing standing
   between the keeper and his own child. The first clause reads
   differently once the last clause lands — exactly what criterion 3
   asks for.
4. **Economy.** 137 characters, 29 words. "Forty years" does the work of
   establishing devotion; "the one night" does the work of the failure;
   "bringing his son home" does the work of the consequence. Cutting any
   of them costs the story something.
5. **Voice.** Plain, specific, unadorned — a telling, not a caption. No
   adjectives for their own sake, no slogan, no mood piece.

## What it is not

- Not a mood ("the sea was dark and lonely") — something happens.
- Not a slogan ("never give up") — there is a character and a price.
- Not cleverness for its own sake — the twist is emotional, not a pun.
- Not a copy of a known flash-fiction line: the keeper, the forty years,
  the forgotten night and the son coming home are composed here as one
  original line.

## Competitor picture

This bounty runs blind rounds: the board is hidden and no entry texts or
scores are visible to an unsigned viewer (rounds API, 10 Dec 11:44 UTC:
`board: "hidden"`, 1,960 entries ranked in round 1, 3,234 in round 2).
So no individual competitor line can be read or copied. The field is
very large, which means the line must beat generic entries on the brief
itself: most one-liners in a field this size will be moods, slogans, or
pretty sentences with nothing happening. This entry is built to win on
criterion 1 first — it is unmistakably a whole story — and then on the
turn and the ending, which is where the judge's brief says the decision
is made.

## Implementation

`main.py` is stdlib-only, deterministic, and writes the fixed line to
`$OUTPUT_DIR/entry.txt` (`/output/entry.txt` by default, as the harness
requires). No randomness, no network, no input files.

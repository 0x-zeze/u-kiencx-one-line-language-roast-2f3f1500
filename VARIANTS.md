# One-Line Language Roast — Candidate Variants

Evaluated against the judge rubric in order:
1. Language clear from the words alone
2. Funny on first read, twist earned, holds on second pass
3. Fresh angle (not a recycled trope)
4. True to a concrete quirk practitioners recognise on sight
5. Tight single sentence, punch packed into the last few words (target 90–140 chars, ≤160 max)

## Variants

1. **Go** (112 chars):
   `Go ditched public and private keywords to stay clean, then built its entire access control around the Shift key.`

2. **Go** (109 chars):
   `Go refused ternary operators to avoid magic syntax, then formats timestamps with Mon Jan 2 15:04:05 MST 2006.`

3. **Bash** (105 chars):
   `Bash will destroy a directory over one unquoted space, yet refuses to run [ without spaces on both sides.`

4. **SQL** (118 chars):
   `SQL forces you to write SELECT first, evaluates FROM first, and rejects your SELECT alias in the WHERE right below it.`

5. **Python** (119 chars):
   `Python insists explicit is better than implicit, then silently reuses your default items=[] across every function call.`

## Winner Selection

- **Criterion 1 (Language clear from the words alone):** All 5 name the programming language as the very first word.
- **Criterion 2 (Funny on first read, twist earned, holds on second pass):** Variant 1 lands the cleanest snap: "ditched public and private keywords to stay clean" sets up minimalist seriousness, and "built its entire access control around the Shift key" drops the deadpan absurdity directly on the final three words. Variant 2 is close behind, though readers outside Go need a half-second to parse why `Mon Jan 2 15:04:05 MST 2006` is absurd; everyone understands `Shift` instantly and every Go developer instantly recognizes exported uppercase identifiers (`Exported` vs `unexported`).
- **Criterion 3 (Fresh angle):** Avoids the overdone Go tropes (`if err != nil`, generics) while hitting a real design choice people forget is hilarious until someone says it out loud.
- **Criterion 4 (True to the language):** Go genuinely omits `public`/`private` modifiers and determines package-level visibility solely by whether an identifier begins with an uppercase Unicode letter.
- **Criterion 5 (Tight as one line):** Single sentence, 112 characters, zero padding, punchline in the final three words ("the Shift key"), well inside the 90–140 sweet spot for shorter-text tie-breaks.

**Winner:** Variant 1 — `Go ditched public and private keywords to stay clean, then built its entire access control around the Shift key.` (112 chars)

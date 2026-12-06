# Strategy (push) — The Excuse You Blurt Out After Wiping Production

## Why a push at all: the round-2 evidence

The live entry ("Okay, I deleted prod, but nobody panic, PagerDuty hasn't even fired yet so— that's my phone. That's PagerDuty. Okay, panic.") was judged in blind round 2 (cutoff 15:05 WIB 6 Dec 2026, field 2,587) at **rank 308, score 568,780** — a 56.878% pairwise win rate. Only the top 8 pay. A 56.9% win rate against the full field (weak tail included) cannot survive the final heat (top 500 + unrated, 3 Swiss rounds + top-10 playoff): the live entry's prize equity is effectively zero. Force_Last means a push replaces it with no re-pick safety — but there is nothing payable to protect at rank 308, so the push risks nothing and is the only path to the paid places.

## Diagnosis: what the judge did not reward

The brief decides on the first differing criterion unless a later one differs by much more, so criterion 2 (comic surprise) dominates. The PagerDuty line's turn is a consequence arriving (the alarm fires, panic follows) — the obvious sequel to deleting production, which criterion 2 explicitly discounts ("rather than restating the obvious cause"). Its interrupted-speech staging also reads as a written device under criterion 3, and its texture is a single brand token under criterion 4. It beats the saturated backup/replica/staging forms (hence rank 308, not 2,000), but loses to lateral-turn lines.

Field evidence gathered for this push: submission-title saturation over 1,826 titles (backup 175, replica 170, staging 117, tab/colour 35, "good news" 33; terraform 0, kubernetes 0, snapshot 0, rows-affected 3, BEGIN/COMMIT 4, clipboard 1), plus the actual lines of the nearest mechanism neighbours — "I wrapped the prod DELETE in a transaction! I did! I just also typed COMMIT, out of, I think, optimism.", "Don't panic, I ran it in a transaction — I just never typed BEGIN.", "I hit Ctrl-C the second I saw prod in the prompt. The terminal just said \"3,214 rows affected\" like it was proud of me.", and "The replica caught it in 40 milliseconds, before I could even hit Ctrl-C — 2.1 million rows, gone." The transaction cluster is thin (a handful of lines) and its existing members end on trailing qualifiers, not buttons.

## The lever

**Self-betrayal with a wrong-concern button.** Keep the first-second spoken voice and the button ending that carried the live line to 308; replace the consequence-turn with a lateral turn the reader cannot pre-complete:

- Criterion 2: the speaker did the safe thing (BEGIN first) and his own fingers overruled him (COMMIT "because my fingers just do that now"), then the closing reassurance lands on the wrong object — "My fingers are fine." Two turns, neither the obvious sequel.
- Criterion 3: a rushed comma-chain confession is raw blurt voice, not staged interruption.
- Criterion 4: BEGIN → DROP → COMMIT is dense, correctly ordered transaction texture in a thin cluster, against the field's 175 backup and 170 replica titles.
- Criterion 5: "My fingers are fine." is a button inside the line; nothing is left hanging.
- Against the nearest neighbour ("COMMIT, out of optimism"), this line wins on the button: optimism trails off, fingers-fine lands.

## Candidate table (push study, scored /5 per criterion)

C1 is a pass/fail gate (on-subject excuse after deleting production); all listed candidates pass. Totals are C2+C3+C4+C5. The live PagerDuty line is re-scored under round-2 evidence, not the original build-time self-score.

| # | Candidate (short form) | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|
| 1 | **Fingers betrayal: BEGIN first, DROP, COMMIT "because my fingers just do that now. Prod is gone. My fingers are fine." (CHAMPION)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Type-to-confirm pride: typed the production database name perfectly, first try; proud; "Then it worked." | 4 | 5 | 5 | 5 | 19 |
| 3 | Indexes pride: "I deleted prod. Four million rows in 0.04 seconds. I know. I KNOW. But honestly? Our indexes were incredible." | 4 | 5 | 5 | 5 | 19 |
| 4 | Terraform: "Terraform said '1 to destroy.' One. I read one like a small number. It was all of the database." | 4 | 4 | 5 | 5 | 18 |
| 5 | Kubernetes default: deleted the namespace with the database in it; "Everything lived in default." | 4 | 5 | 5 | 4 | 18 |
| 6 | Clipboard dry-run: "'--dry-run' is still in my clipboard. I can paste it for you. Production cannot be pasted." | 4 | 4 | 4 | 5 | 17 |
| 7 | All-hands screen share: "that was me deleting production. The screen share is STILL on." | 4 | 5 | 3 | 5 | 17 |
| 8 | Up-arrow: "Yesterday's command. It worked great yesterday. Yesterday it was staging." (staging payoff saturated) | 3 | 5 | 4 | 5 | 17 |
| 9 | Live PagerDuty line (re-scored on R2 evidence: consequence-turn, staged interruption, single-token texture) | 3 | 3 | 4 | 5 | 15 |
| 10 | PITR absurd date (cluster occupied: "Point-in-Time Recovery, 2019" ×2 in field) | 3 | 4 | 4 | 4 | 15 |
| 11 | Backup/replica/staging reassurance-inversions (saturated; live line already beats them) | 2 | 4 | 4 | 5 | 15 |

## Pairwise: champion against the live line

- **C1:** tie. Both state the deletion explicitly ("I deleted prod" / "ran the DROP… Prod is gone").
- **C2:** champion, clearly. The live turn (pager fires) is the expected consequence of the setup; the champion's turns (fingers overrule the safety step, then concern for the fingers) are lateral. Round 2 priced the live turn at 56.878% — the judge does not reward consequence-turns at the top of this field.
- **C3:** champion. Rushed confession versus staged mid-word interruption with flat double identification.
- **C4:** champion. A three-step SQL sequence versus one brand token.
- **C5:** champion narrowly. Both end on buttons; "My fingers are fine." is the less pre-completable of the two. The champion is also 124 bytes to the live line's 125, winning an exact win-rate tie-break.

The first differing criterion (C2) decides, and every later criterion agrees. This is a validated lever, not a marginal tweak: it changes the turn type the judge prices, keeps the voice and button that already proved out at rank 308, and moves to denser texture in a thinner cluster.

## Gate verdict

PUSH. The champion credibly contends for the top 10 (top 8 paid): lateral double-turn, genuine blurt voice, hard transaction texture, button ending, thin cluster, and a head-to-head win over the live line on criteria 2–5. Holding preserves a rank-308 entry with no payable equity; pushing risks nothing payable and is the only route to the paid places.

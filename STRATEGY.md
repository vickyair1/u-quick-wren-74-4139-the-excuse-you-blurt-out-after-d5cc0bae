# Strategy — The Excuse You Blurt Out After Wiping Production

## The judge brief (criteria in order)

The judge is make.fun's comedy club judge ("who has heard every developer excuse at least twice"), comparing two lines at a time and picking the one that would make a room full of developers laugh hardest:

1. A one-line excuse a developer gives after deleting the production database; anything off that subject loses to any on-subject excuse.
2. Comic surprise: the laugh turns somewhere the reader could not see coming, rather than restating the obvious cause.
3. It sounds like something a developer would actually blurt out in the first second after the deploy, in a real voice rather than a written gag.
4. Specific developer texture: the trade's own details (migrations, backups, replicas, staging) used in a way that lands.
5. The joke is complete by the time the line ends, with the funny part arriving inside the line itself.

Length does not count; an exact tie on win rate goes to fewer bytes, then earlier receipt. Gate: UTF-8 text of 1–140 characters. Blind rounds (3 rounds; cutoffs 07:05 and 15:05 WIB 6 Dec 2026, final at the 23:05 WIB deadline) mean the board shows no ranks — the lever must come from the brief plus the field's saturation pattern.

## Field scan (1,826 submissions at build time)

The leaderboard is blind (0 rows), so saturation was measured from all 1,826 submission titles in the competition detail payload (501 carry the default/generic title). Title-word clusters:

- backup: 175 — dominated by "the backup was inside/on the same server as the database I deleted"
- replica: 170 — dominated by "the replica replicated the DROP / lag finally zero"
- staging: 117 — dominated by "it was just staging — why does staging have customers?"
- drop: 108, migration: 53, cat: 55, "good news": 33, tab/colour confusion: 27
- Thin or empty: on-call / PagerDuty 0, terraform 0, kubernetes 0, snapshot 0, S3 0, point-in-time recovery 3, undo/Ctrl+Z 5, rows-affected 14

The field's dominant structure is reassurance-inversion with a dead fact: "don't panic, we have X — X is gone." The structure wins on criteria 3–5 but is exhausted on criterion 2: after 175 backup lines, the reader sees the inversion coming. The winning move keeps the reassurance-inversion skeleton and replaces the dead fact with a live event in an unoccupied cluster.

## The lever

**Interruption by consequence.** The champion's reassurance ("PagerDuty hasn't even fired yet") is cut off mid-clause by the pager firing on the speaker's own phone. Three properties separate it from the field:

- Criterion 2: the turn is an event arriving during the excuse, not a fact revealed after it. The reader cannot pre-complete "so—" because the phone is not in the setup.
- Criterion 3: interrupted speech is the most literal form of "blurted in the first second" — the line's grammar breaks the way real speech breaks.
- Criterion 4: PagerDuty is specific trade texture in a cluster with zero competing titles, against 175 backup and 170 replica titles.

The closing reversal ("Okay, panic." cancelling "nobody panic") gives criterion 5 a button inside the line: the joke ends by the speaker overruling himself.

## Candidate table (18 candidates, scored /5 per criterion)

C1 is a pass/fail gate (on-subject excuse after deleting production); all candidates pass except #9, noted. Totals are C2+C3+C4+C5.

| # | Candidate (short form) | C2 | C3 | C4 | C5 | Total |
|---|---|---|---|---|---|---|
| 1 | **PagerDuty interruption: "nobody panic, PagerDuty hasn't even fired yet so— that's my phone. That's PagerDuty. Okay, panic." (WINNER)** | 5 | 5 | 5 | 5 | **20** |
| 2 | Rows-affected pride: "it said 4.2 million rows affected and my honest first thought was 'wow, fast query.'" | 5 | 4 | 5 | 5 | 19 |
| 3 | Type-to-confirm pride: typed the database name perfectly, first try; proud for half a second | 5 | 4 | 5 | 4 | 18 |
| 4 | Up-arrow history: re-ran yesterday's DROP; "yesterday's DROP worked great, by the way" | 4 | 5 | 4 | 5 | 18 |
| 5 | Autocommit muscle memory: typed BEGIN, then typed COMMIT because "my fingers just do that now" | 4 | 5 | 5 | 4 | 18 |
| 6 | Clipboard dry-run: copied '--dry-run' to paste in; still in the clipboard, never pasted | 4 | 5 | 4 | 4 | 17 |
| 7 | Table-naming chaos: real table is 'users_prod_v2_FINAL'; dropped 'users' like a reasonable person | 4 | 4 | 5 | 4 | 17 |
| 8 | Ctrl+Z in psql: pressed it twice; "it is not undoing" | 4 | 5 | 4 | 4 | 17 |
| 9 | Screen-share to the all-hands (C1 borderline: reaction to being seen, weaker as an excuse) | 4 | 5 | 3 | 5 | 17 |
| 10 | Indexes pride: finished in 0.04s, four million rows; "our indexes were really good" | 4 | 4 | 5 | 4 | 17 |
| 11 | Backup restore test: restores perfectly, tested in 2023 on a twelve-row database | 3 | 4 | 4 | 4 | 15 |
| 12 | Confirmation speed: hit yes before finishing reading the question | 3 | 5 | 3 | 4 | 15 |
| 13 | Both monitors are prod | 3 | 5 | 3 | 4 | 15 |
| 14 | WHERE 1=1 taken as a yes (near-identical line already in field titles) | 3 | 4 | 4 | 4 | 15 |
| 15 | Replica three seconds behind, long enough to copy the DROP (saturated cluster, 170 titles) | 2 | 4 | 5 | 4 | 15 |
| 16 | Backup was inside the deleted database (saturated cluster, 175 titles) | 2 | 4 | 4 | 5 | 15 |
| 17 | Staging has 40,000 paying customers (saturated cluster, 117 titles) | 2 | 5 | 4 | 4 | 15 |
| 18 | Cat typed DROP TABLE users (cat cluster, 55 titles) | 2 | 3 | 2 | 4 | 11 |

## Pairwise: winner against the runner-up (#2)

- **C1:** tie. Both are spoken excuses in the first second after the wipe.
- **C2:** winner. #2's turn (he admired the speed) is a confession the reader half-expects once "rows affected" appears; the winner's turn (the phone) is not in the setup at all.
- **C3:** winner. #2 narrates a past thought ("my honest first thought was") — a written recollection. The winner is live interrupted speech.
- **C4:** #2 narrowly. "4.2 million rows affected" is a harder number than "PagerDuty", though PagerDuty is the more recognisable trade signal and sits in an empty cluster.
- **C5:** tie on completeness; #2 is shorter (93 bytes vs 125), which only matters on an exact win-rate tie.

The brief lets the first differing criterion decide unless a later one differs by much more. C2 and C3 both favour the winner, and the C4 deficit is narrow. Expected head-to-head margin: 3–4 of 5. Against the saturated backup/replica/staging forms the margin is wider, because those lines lose C2 outright to a turn they cannot make.

## Gate verdict

Credible top-10 contender (top 8 paid), built to contend for rank 1: it keeps the field's proven reassurance-inversion structure, moves it to the one major texture cluster with no competition (the pager, 0/1,826 titles), and converts the inversion from a revealed fact into a live interruption — the only candidate that scores 5 on both of the brief's top-weighted comic criteria (surprise and blurted voice) at once.

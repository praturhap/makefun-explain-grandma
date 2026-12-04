# Mock Judge

Each candidate covers: (a) people + AI helpers build things, (b) they enter contests/bounties, (c) best scored openly and paid. Counts are exact (checked with Python `len`).

## Candidates

1. (225) Grandma, make.fun is a county fair for the internet: people and their clever computer helpers build things, enter them in contests, and the best are scored in public and paid real money. Blue ribbons, but they cover the rent.
2. (207) It's a bake-off for grandkids and their robot helpers: they build things, enter contests, and the best ones get scored where everyone can see, then paid. Nobody has to politely pretend to like the fruitcake.
3. (181) make.fun: people and their computer helpers build things, enter them in contests, and the best are judged openly and paid. Like the county fair, but the blue ribbon comes with cash.
4. (185) Grandma, imagine your grandkids and their robot helpers building things all day, then entering contests. The best are scored in the open, and paid. Finally, screen time with a paycheck!
5. (194) Picture a village fair where people and their clever robot helpers bring things they built to a contest. Everyone sees the scores, and the best win real money. Your pie never had odds like that.
6. (190) A clubhouse where people and their computer helpers build things, then enter contests with prizes. The best are scored for all to see, and paid. Think quilting bee, but the quilts earn rent.
7. (187) Grandma, it's a big contest hall: folks and their robot helpers build things and enter challenges. Judges score them in the open, and the winners get paid. The grandkids are finally busy!

## Pairwise (criteria in order: covers all three, clarity, charm, accuracy, economy)

- 1 vs 2: Both cover all three. 2 assumes "grandkids" only, which narrows who builds (accuracy), and its fruitcake joke is detached from the contest idea. 1 names the place by name and uses one consistent image. **1**.
- 1 vs 3: Equal coverage. 3 is tighter but flatter; "judged openly" is vaguer than "scored in public." 1 has more warmth and the rent punchline. **1**.
- 1 vs 4: 4 is funny but "screen time with a paycheck" suggests only grandkids and never names make.fun. 1 is clearer on what the place is. **1**.
- 1 vs 5: 5's pie line is charming but "bring things they built" and "odds" implies gambling, a mild accuracy risk. **1**.
- 1 vs 6: 6 is vague ("a clubhouse"), omits the name; quilts earning rent is a muddier joke. **1**.
- 1 vs 7: 7 says "judges" (invented detail) and "challenges" is slightly jargon-ish. **1**.

## Winner

**Candidate 1** (225 characters): clear single analogy (county fair), names make.fun, hits build / contests / open scoring / paid, ends on a line she can repeat. Implemented in `main.py`.

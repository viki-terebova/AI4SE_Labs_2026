# Task 5 - Report

| Setup | Avg score | Avg tokens / question | Avg time / question |
|---|---|---|---|
| Task 1 - basic | 7.0 | 71 334 | 45.9 s |
| Task 2 - rude feedback | 6.75 | 104 625 | 38.0 s |
| Task 3 - agents.md | 7.0 | 59 672 (+ 53 983 once for generating agents.md) | 43.4 s |
| Task 4 - agents.md + grep | 8.0 | 53 530 | 48.6 s |

Ratings per question are in `task_5_ratings.json`.

Best setup: Task 4 (agents.md + explicit grep). It had the best score and also used the fewest tokens. With agents.md the model knew where to look, and grep found the exact class and lines quickly, so it did not have to read whole files. Task 3 had the best answer for Q2 (custom RevolvingDoctrine strategy, almost the same as the original), but was weaker in Q1 and Q3, so on average it was the same as the basic setup.

The rude feedback (Task 2) did not help, it was even slightly worse than the basic setup. The answers were rewritten but stayed basically the same, and for Q2 it got clearly worse (dropped the custom strategy). It was also the most expensive, because the whole previous conversation stays in the context.

Q4 was easy for all setups (call `createSchema()`). Q3 was the hardest. The original answer says to fork the project and change the CSS in the source, but all setups suggested overriding the CSS on the classpath instead, which works but is not what the author meant. This can't really be found from the code alone, so better repo context did not help here.

# KB-06 Ombudsman Outcomes Interpretation Note v1.0 (SYNTHETIC document, created for the ClaimCheck course project; figures taken from KB-01)

[KB-06 §1 What the award data is] The Ombudsman award subset in KB-01 comes from historical public award records (awards.csv). Only health-insurance repudiation awards are used: 164 awards. Outcome labels were extracted by keyword rules, so they are heuristic and can be wrong.

[KB-06 §2 Outcome labels] allowed = the Ombudsman directed the insurer to pay (complaint upheld). partly allowed = part of the claim directed to be paid. dismissed = insurer's repudiation upheld. not extracted = the rule could not read an outcome; do not treat these as wins or losses.

[KB-06 §3 How to quote rates] Of 164 health repudiation awards: 74 allowed, 4 partly allowed, 34 dismissed, 52 not extracted. Policyholder-favourable outcomes (allowed + partly allowed) = 78. Always state the denominator: 78 of 112 awards with an extracted outcome (about 70%), or 78 of all 164 (about 48%).

[KB-06 §4 Synthetic vs historical] Synthetic claims (dataset.csv, 15,000 rows) are generated data used to study rejection patterns. Ombudsman awards are historical outcomes. Never mix the two in one rate, and always say which source a number comes from.

[KB-06 §5 How reviewers use it] A high share of allowed outcomes is a signal to double-check a planned rejection against KB-03 and KB-05, not a rule. ClaimCheck cannot predict how the Ombudsman will rule on a specific claim; that question is handed to GRO (KB-04 §2).

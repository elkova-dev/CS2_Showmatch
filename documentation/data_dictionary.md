# Data dictionary

`tournaments.csv`: one row per Major; viewer metrics are tournament-level.

`showmatches.csv`: one row per exhibition showmatch; showmatch_live_viewers intentionally blank because segment-level values were not verified.

`sponsorship_evidence.csv`: only public evidence and scope limitations; showmatch_specific is true only when the VOD is explicitly branded for that match.

`scenario_assumptions.csv`: planning inputs for a sensitivity model; not source-derived facts.

Blank numeric cells are unknown/not available, not zero.

`showmatch_participants.csv`: source-reported or announced player/coach rows, not independent identity verification.

`source_register.csv`: source ID, publisher, title, type, URL, supported claim, review method, review limitation and review date.

`scenario_results.csv` and `sensitivity_results.csv`: generated from the baseline assumptions by Python, not observed outcomes.

`data_validation_results.csv`: automated structural and consistency checks, not independent external fact verification.

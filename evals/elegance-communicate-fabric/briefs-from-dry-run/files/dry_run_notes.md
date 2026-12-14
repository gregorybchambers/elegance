dry run notes, renewals pipeline (not built yet, no semantic model)

- ran silver->gold renewals notebook in dev on a 10% sample of CRM accounts (dry run 2026-12-09, run id dr-0412)
- nightly full load on the sample: 6 min, ~0.4% of F64 daily CU
- hourly incremental on the sample: 40s per run, ~1.1% of F64 daily CU summed over 24 runs
- scaled linearly to 100% that's roughly 4% (nightly) vs 11% (hourly) of capacity. haven't tested full volume
- sales ops (Priya) says reps act on renewal risk same day, so nightly means a lag of up to 24h
- pytest on the transform: 18 pass, 1 fails (accounts with two open renewals get double counted). fix is easy
- hourly needs the CRM API quota raised, Marco thinks that's ok but not confirmed
- we should probably just do hourly. also somebody should run the full volume test first

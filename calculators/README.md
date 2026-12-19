# Working Calculators

Three standard-library Python 3 scripts for sizing agent costs, context growth, and weekly quota burn before you ship a workflow.

## Run them

```bash
python3 calculators/token_cost_calc.py --turns 18 --system-tokens 4500 --avg-tool-tokens 2200 --cache-hit 0.85
python3 calculators/weekly_limit_estimator.py --tasks-per-week 12 --avg-turns 20 --verbosity low
python3 calculators/context_budget_sim.py --window 200000 --turns 35 --tool-output 3800
```

Every script also runs with sensible defaults when called with no flags.

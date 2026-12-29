# Task 4: Queue-Time Reduction Plan

This package analyses Shwetsar's fictional evening milk-centre queues for 16–22 November 2026.

## Main deliverable
- `Task4_Queue_Time_Reduction_Plan.xlsx` — completed workbook with centre wait summary, visit-level waits, C06 rush chart, survey analysis, scenario results and recommendation.
- `outputs/board_brief.md` — board recommendation and costs.
- `outputs/centre_wait_summary.csv`, `outputs/survey_summary.md`, `outputs/scenario_results.csv` — supporting outputs.
- `data_issues.md` — timestamp/data quality log.
- `charts/` — charts used in the workbook and brief.

## Key results
- Slowest baseline centre: C06 Jambhulwadi, P90 51.84 minutes.
- C06 peak arrival half-hour: 18:00–18:30, 724 visits across the seven evenings.
- C06 recommended fix: repair analyser-to-printer link (Option C), ₹12,000; modelled P90 17.36 minutes.
- Recommended full plan: ₹5,33,100 in year one, within the ₹5,50,000 budget.

## Important treatment decisions
See `data_issues.md`. C03's 21 Nov visits are excluded because token times are missing; C08's 19 Nov collection-unit clock is corrected by +1 hour; C09's missing pour-end values are imputed only for replay service times.

## Method
A visit is one centre/date/token group. Wait is first `pour_start` minus `token_at`. The baseline pools valid visit waits per centre. Survey weights are registered members in each centre × herd-band cell divided by respondent count in that cell. Option B uses the weighted share of Q3=4/5 answers where Q5 is not "no phone", excludes DK, and averages 100 random replay runs. Options are modelled with the cost sheet's year-one costs.

## Rebuild the core analysis (optional)
From this folder, run:
```bash
pip install -r requirements.txt
python analysis.py
```
The script reads the supplied CSVs from `data/` and rebuilds the core centre summary, survey tables, scenario results and charts. The included workbook and board brief are the finished presentation files.

## How to use
1. Open `Task4_Queue_Time_Reduction_Plan.xlsx` in Excel or upload it to Google Sheets.
2. Review `Start Here`, then the `Centre Summary`, `C06 Rush`, `Survey by Centre`, `Scenario Results` and `Recommendation` tabs.
3. For a public submission, upload the workbook and supporting `outputs/`, `charts/`, and `data_issues.md` files to a public GitHub repository, or submit the Google Sheets share link if using the basic task route.
4. Set Google Drive/GitHub access so the reviewer can open the work without signing in.

All supplied data are synthetic and created for training.

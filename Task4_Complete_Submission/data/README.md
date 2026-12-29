# Task 4: Queue-Time Reduction Plan

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full version. It is optional.

**Field:** Data Analytics | **Level:** Capstone | **Time:** about 31 hours
**Organisation:** Shwetsar Milk Producers' Cooperative Union (fictional)

---

## The situation

Every evening, Shwetsar's members (fictional) bring their milk to the village centre after milking. At some centres the line is long. Members wait in the open, the milk warms up, and children who bring the milk get home late for homework. In the October member survey, waiting time came up again and again.

The board has **₹5,50,000** for 2027 and a clear target: **at every centre, 9 in 10 evening visits should wait 20 minutes or less.** It is considering four options: a second measuring lane, fixed arrival slots sent by SMS, repairing a broken printer link, and opening earlier.

You are the analyst. You have one full week of evening pour logs from 10 centres, the October survey and the cost sheet. The board wants a plan it can approve: which option at which centre, what it will cost, what waits members can expect afterwards, and how sure you are.

## What you will produce

1. **Wait-time baseline**: one row per centre showing how long members really wait today.
2. **Survey results**: correctly weighted answers on fixed slots and phones.
3. **Scenario results**: modelled waits for each option at each centre that misses the target.
4. **Board brief** (2 pages or fewer): the recommended plan within budget, with risks.
5. A **public GitHub repository** that rebuilds all of it from the kit files.

## What is in this kit

| File | What it is |
| --- | --- |
| `pour_log_evening_16-22nov2026.csv` | 21,612 pours from 10 centres, 7 evenings (Mon 16 to Sun 22 Nov 2026). Columns: `centre_code`, `date`, `token_no`, `member_ref` (coded), `species`, `litres`, `token_at` (arrival, from the token machine), `pour_start`, `pour_end` (from the collection unit), `lane`. A member with cow and buffalo milk has two rows under one token. |
| `centres_evening.csv` | The 10 centres: name, members, lanes today, token and service start times, and whether there is space for a second lane. |
| `centre_notes.md` | How the evening shift runs, and what went wrong at some centres this week. |
| `member_survey_oct2026.csv` | 516 survey responses: centre, herd band, average evening litres and six questions. |
| `survey_codebook.md` | Question wording, answer codes, the skip rule and how the sample was drawn. **Read before you weight anything.** |
| `member_frame_oct2026.csv` | Registered members per centre and herd band. You need it for the weights. |
| `options_and_costs.md` | The target, the budget, the four options, their costs and the exact rule for modelling each one. |
| `queue_replay.py` | A small, standard-library Python helper that replays arrivals through a first-come-first-served queue with any number of lanes. Run `python queue_replay.py --selftest` first. |
| `centre_wait_summary_template.csv` | Columns for your baseline table (10 rows). |
| `scenario_results_template.csv` | Columns for your scenario table. |

## Tools

Python 3 with pandas and matplotlib in Jupyter, VS Code or Google Colab, and a free GitHub account. The helper uses only the standard library. No paid software or paid APIs.

## Steps

1. **Read everything first.** Read `centre_notes.md`, `survey_codebook.md` and `options_and_costs.md`. Write down every rule you must follow and every data problem the notes hint at.
2. **Turn pours into visits.** One visit = one token at one centre on one evening. Arrival = `token_at`. Wait = first `pour_start` minus `token_at`. Service = last `pour_end` minus first `pour_start`.
3. **Check the timestamps before you trust them.** Look for negative waits, blank times, impossible orders and whole evenings that look different from the rest. Decide how to treat each problem, and log it in `data_issues.md` with the rows affected and what you did.
4. **Build the baseline.** For each centre: visits and pours per evening, mean service per pour, P50 and P90 wait for the week (all evening visits pooled), share of visits waiting over 30 minutes, and the busiest 30 minutes. Fill `centre_wait_summary.csv`. Chart P90 by centre against the 20-minute target.
5. **Find out why waits differ.** Compare arrival patterns, number of visits, lanes and service time per pour. Look at service time against litres. Is any centre slow for a reason that has nothing to do with how many members it has?
6. **Check the helper, then use it.** Replay at least one real centre-evening with its real number of lanes. Your replayed waits should match the logged waits almost exactly. Report how closely they matched. Only then model the options.
7. **Weight the survey.** Clean Q3 (numbers and words, DK). Build weights from the frame (members in the centre and herd band divided by respondents in that cell). Report Q3 acceptance (4 or 5) unweighted, weighted by members, and weighted by evening litres. Explain why they differ and which one answers which question. Report the share with no phone. Code the Q6 comments into 5 to 8 themes and count them.
8. **Model the options.** For every centre above the target, model each option that applies, exactly as `options_and_costs.md` says. Use your weighted survey for the slot compliance rate. Repeat random runs at least 20 times. Fill `scenario_results.csv` with the modelled P90 and year-1 cost.
9. **Choose the plan and write the brief.** Pick the cheapest set of options that meets the target at every centre within ₹5,50,000, or explain clearly why that is not possible and what you would do instead. Name the risks: for example, how sure you are about each centre's slot compliance with only about 50 survey answers per centre, and what to measure after the change.

## Deliverables

One **public GitHub repository** with:

- `README.md`: what the project is, how to run it (Python version, packages, the order to run things) and a link to the board brief.
- Your notebook(s) or scripts. They must read the kit files from a `data/` folder and rebuild every output.
- `data_issues.md`: every data problem, rows affected and how you treated it.
- `outputs/centre_wait_summary.csv` (template columns, 10 rows)
- `outputs/survey_summary.md` (or `.csv`): Q3 acceptance three ways, by herd band and by centre, with respondent counts; phone shares; comment themes.
- `outputs/scenario_results.csv` (template columns)
- `charts/`: at least the P90-by-centre chart (now and after your plan, with the 20-minute line) and one arrivals-by-time chart for the busiest centre.
- `board_brief.pdf` (or `board_brief.md`), 2 pages or fewer.

Do not upload anything except the kit files and your own work.

## Also part of this project: Internship report and slides

Write your internship report (1,200 to 1,800 words) and 6 to 8 slides about all your projects so far. Follow internship_report_guide.md: for each project say what was asked, what you did, the result with real numbers, what went wrong and what you learned. Practise the talk twice, and answer the five viva questions of the guide in writing. Many colleges grade an internship on these three things.

- **Hand in:** internship_report (PDF or .md), slides (PDF) and viva_answers.md, in the same place as the rest of your work
- **Your reviewer checks:** The internship report has a section for each project with real numbers and an honest account of what went wrong, the slides fit a five-minute talk, and the viva answers are in your own words.

## How to submit

1. Open your repository link in a private (incognito) window. It must open without signing in.
2. Paste the link into the Task 4 box on your Torodo dashboard and submit.
3. A person reviews every submission within 24 hours. If something needs fixing, you will see the reviewer's note on your dashboard and can resubmit.

## Acceptance criteria

The reviewer will check that:

1. The repository is public, its README explains how to run the analysis, and every output file listed above is present.
2. `centre_wait_summary.csv` has 10 rows, and your P90 waits are within ±2 minutes of the reviewer's figures for at least 8 of the 10 centres.
3. `data_issues.md` lists each timestamp problem with rows affected and the treatment, and your treatment is applied in the numbers.
4. You show a replay check of a real centre-evening and report how closely the replayed waits matched the log.
5. The survey summary reports Q3 acceptance unweighted, weighted by members and weighted by litres, with the weighting method stated. Your member-weighted figure is within ±3 percentage points of the reviewer's.
6. `scenario_results.csv` covers every centre above target with every option that applies, and your plan's total year-1 cost is ₹5,50,000 or less. Each centre in the plan has a modelled P90 of 20 minutes or less, or the brief says plainly why not.
7. The board brief is 2 pages or fewer, opens with the recommendation, includes a cost table and names at least two risks or uncertainties with what you would monitor.

## Self-check before you submit

- How many visits had a negative wait, and what did you do with them?
- Does your replay with the real lanes reproduce the logged waits on a normal evening? If not, what is different?
- Which herd band did the survey over-sample, and how did that change the acceptance figure?
- For the slot option, did you use your weighted compliance rate for each centre and at least 20 random repeats?
- Is there a centre where a cheap fix beats a second lane? How did you find it?
- If a board member reads only your first paragraph, will they know what to approve and what it costs?

## Data notice

All data is synthetic and created for Torodo. Shwetsar, its centres, members and survey are fictional. Costs are invented for practice. Any resemblance to a real cooperative or village is a coincidence.

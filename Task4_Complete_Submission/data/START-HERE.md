# Start here: Task 4, Queue-Time Reduction Plan

This is all you need for your certificate. `README.md` describes the full version. It is optional, for those who want to do more.

## Steps

1. **Open the queue data.** Open pour_log_evening_16-22nov2026.csv in Google Sheets. token_at is when a farmer arrived, pour_start is when the milk was poured.
2. **Keep one row per visit.** Sort by pour_start, then remove duplicates on centre_code, date and token_no. Now each visit has one row.
3. **Calculate the wait.** Add a column with the wait in minutes: pour_start minus token_at. Leave out empty or negative values and note how many there were.
4. **Compare the centres.** Make a pivot table with the average and the longest wait for each centre. Draw a bar chart of the average wait.
5. **Find the busy time.** For the slowest centre, count how many farmers arrive in each half hour. Draw this as a chart. When is the rush?
6. **Ask the farmers.** Open member_survey_oct2026.csv. What share would use a fixed time slot (q3_would_use_fixed_slot)? Compare it for each centre.
7. **Suggest one fix.** Read options_and_costs.md. Choose one option for the slowest centre. Say in 5 to 8 sentences why, and what it costs.
8. **Check your fix.** Name one thing that could go wrong with your fix, and one number you would watch in the first month.

## What you submit

- One Google Sheet with the table, the bar chart and your suggestion

Write this title at the top of your work: **Task 4: Queue-Time Reduction Plan**

Paste one link that opens without signing in into Task 4 on your Torodo dashboard. More links go into the note for your reviewer.

## What your reviewer looks for

- All 10 centres are in the table with their average and longest wait.
- The chart shows clearly which centre is slowest.
- Your suggestion comes from the list of options and names its cost.
- The rush hour and the survey answer support your suggestion.

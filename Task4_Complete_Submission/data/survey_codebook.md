# Member survey, October 2026: codebook

Shwetsar Milk Producers' Cooperative Union (fictional)
File: `member_survey_oct2026.csv`

## How the sample was drawn

- Field officers (FO-1 to FO-4) interviewed members of the 10 centres between 5 and 24 October 2026.
- Members were sampled **within each centre and herd band** at different rates:

| Herd band | Share of members sampled |
| --- | --- |
| 1-2 animals | 12% |
| 3-5 animals | 22% |
| 6+ animals | 55% |

- Larger farmers were sampled at a higher rate on purpose, so that there would be enough of them to report on.
- About three in four sampled members agreed to answer.
- `member_frame_oct2026.csv` gives the number of registered members in each centre and herd band. Use it to build weights.

## Columns

| Column | Meaning |
| --- | --- |
| `resp_id` | Response number. Not linked to any member identity. |
| `centre_code` | Centre the member pours at. |
| `herd_band` | 1-2 animals, 3-5 animals or 6+ animals (from cooperative records). |
| `interview_date`, `interviewer` | When and by whom. |
| `avg_evening_litres_oct` | The member's average evening litres in October, from cooperative records. Added by the office before names were removed. |
| `q1_usual_evening_wait` | Q1. "On a usual evening, how long do you wait before your milk is measured?" under 10 min / 10-20 min / 20-40 min / over 40 min / I do not pour in the evening |
| `q2_biggest_problem` | Q2. "What is the biggest problem for you with the cooperative right now?" One answer: Waiting time at the centre / Payment timing / Trust in fat reading / Rate per litre / Other |
| `q3_would_use_fixed_slot` | Q3. "If the centre sent you a fixed 30-minute arrival slot for the evening by SMS, would you use it?" 1 Strongly disagree, 2 Disagree, 3 Not sure, 4 Agree, 5 Strongly agree, DK = don't know. Tablet interviews stored the number. Paper forms were typed in later as words. |
| `q4_possible_slots` | Q4. Asked only if Q3 was 3, 4 or 5. "Which of these slots could you usually manage?" A 17:00-17:30, B 17:30-18:00, C 18:00-18:30, D 18:30-19:00, E 19:00-19:30. Several answers allowed, separated by `;`. |
| `q5_phone` | Q5. "Which phone do you use?" basic phone / smartphone / shared phone / no phone |
| `q6_comment` | Q6. Any other comment. The field officer's short summary in English, sometimes with the member's own Hindi or Marathi words. Optional. |

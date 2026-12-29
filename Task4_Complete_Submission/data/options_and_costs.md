# Evening queues: target, budget and options

Shwetsar Milk Producers' Cooperative Union (fictional)
Prepared by the Accounts office for the board meeting. Figures are fictional.

## The board's target

On a normal week, the **90th-percentile evening wait** at every centre should be **20 minutes or less**.

- **Wait** = time from a member's token (`token_at`) to the start of their first pour (`pour_start`).
- **90th-percentile (P90)** = pool every evening visit at a centre for the week; 9 in 10 visits wait this long or less. Use linear interpolation (the default in pandas, numpy and `queue_replay.percentile`).

## The budget

**₹5,50,000** for calendar year 2027, covering one-time and running costs in the first year.

The board will not fund a second lane at a centre where a cheaper option meets the target.

## Options

Options can be combined at one centre. Their costs add up.

### Option A: second lane

An extra milk collection unit (scale, analyser and slip printer) and a part-time operator.

| Item | Cost |
| --- | --- |
| Equipment, one-time | ₹1,45,000 |
| Part-time operator | ₹6,500 per month |
| **Year-1 total** | **₹2,23,000 per centre** |

Only centres with one lane today and space for another (see `centres_evening.csv`).
**Model it as:** replay the week with one more lane.

### Option B: evening arrival slots by SMS

Each member who signs up gets a fixed 30-minute evening slot (A 17:00-17:30, B 17:30-18:00, C 18:00-18:30, D 18:30-19:00, E 19:00-19:30) by SMS.

| Item | Cost |
| --- | --- |
| Set-up and training, one-time | ₹15,000 per centre |
| Slot coordinator (volunteer honorarium) | ₹1,500 per month |
| SMS | ₹0.25 per member per week (52 weeks, all registered members) |

Year-1 total per centre = 15,000 + 18,000 + 0.25 x 52 x members registered.

**Model it as** (use this rule so everyone's results can be compared):

1. **Compliance rate** for a centre = the weighted share of valid Q3 answers that are 4 or 5 **and** where Q5 is not "no phone". Leave DK answers out of the denominator. Use the survey weights you built.
2. For each visit, with probability equal to the compliance rate, replace its arrival time with a random time inside one of the five slots. Each slot is equally likely and the time is uniform within the slot.
3. Other visits keep their real arrival time. Service times do not change.
4. Repeat the whole week at least 20 times with different random draws and report the average P90.

### Option C: repair the analyser-to-printer link

₹12,000 one-time. Only useful where the operator types readings in by hand (see `centre_notes.md`).
**Model it as:** estimate from the pour log how many seconds hand-typing adds to each pour, compared with other centres and similar litres. Remove that time from each pour at that centre and replay.

### Option D: start evening service at 16:30

Tokens are still issued from 16:45. Operator overtime is ₹2,000 per month, so **₹24,000 per centre** in year 1.
**Model it as:** replay with service allowed from 16:30 instead of 17:00.

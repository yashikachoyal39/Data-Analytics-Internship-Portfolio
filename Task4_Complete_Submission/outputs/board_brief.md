# Board brief: Evening queue-time reduction plan

## Recommendation

Approve a **₹5,33,100** first-year plan for five centres: add a second lane at C03 and C10, repair the analyser-to-printer link at C06, and introduce SMS arrival slots at C08 and C09. This is **₹16,900 below** the ₹5,50,000 budget. The replayed P90 is at or below 20 minutes at all five currently above-target centres; the other five centres already meet the target on the observed week.

## Cost and expected result

| Centre | Recommendation | Year-1 cost | P90 now | Modelled P90 after |
|---|---|---:|---:|---:|
| C03 Dongarpada | A – second lane | ₹223,000 | 46.46 min | 5.08 min |
| C06 Jambhulwadi | C – repair analyser/printer link | ₹12,000 | 51.84 min | 17.36 min |
| C08 Limbgaon | B – SMS arrival slots | ₹37,810 | 42.98 min | 14.46 min |
| C09 Nandwal | B – SMS arrival slots | ₹37,290 | 26.85 min | 7.57 min |
| C10 Padali Budruk | A – second lane | ₹223,000 | 34.49 min | 1.67 min |


The plan uses year-one costs from the cost sheet. Option B costs include setup/training, 12 months of coordinator honorarium and 52 weeks of SMS for all registered members at that centre.

## Why these options

- **C03:** the second lane is the only tested option that meets the target; SMS slots average 21.56 minutes and earlier opening does not address the later peak. C03's 21 Nov arrival data are missing, so its result is based on six usable evenings.
- **C06:** repairing the broken analyser-to-printer link is estimated to remove 11.46 seconds per pour after adjusting for litres and species. Replay reduces P90 from 51.84 to 17.36 minutes for ₹12,000, avoiding a ₹223,000 second lane.
- **C08 and C09:** SMS slots meet the target in the 100-run average replay, at ₹37,810 and ₹37,290 respectively.
- **C10:** SMS slots and earlier opening do not meet the target; the second lane reduces modelled P90 to 1.67 minutes.

## Evidence and method

The baseline is pooled across valid evening visits per centre, using first `pour_start` minus `token_at` and linear-interpolated P90. Visits are grouped by centre, date and token so cow/buffalo pours under one token count as one visit. The survey contains 516 responses; 494 have valid Q3 answers after excluding DK. Q3 acceptance is 49.6% unweighted, 56.1% member-weighted and 50.0% evening-litre-weighted. Option B compliance uses the centre-level member-weighted share of Q3=4/5 responses with a phone, excluding DK. Each SMS scenario was repeated 100 times with random slot assignments. The queue replay helper was checked on C02, 17 Nov: 242 waits matched exactly.

## Risks and first-month monitoring

1. **Slot uptake uncertainty:** only 33–71 survey responses per centre are available. Track actual slot adherence, no-shows, and P90 weekly at C08/C09; adjust slot allocation if compliance is lower than estimated.
2. **C06 repair effect uncertainty:** the 11.46-second reduction is estimated from cross-centre pour-time comparisons, not a measured post-repair trial. Track mean service seconds per pour and P90 weekly after repair.
3. **Timestamp limitations:** C03 on 21 Nov has no `token_at`; C08 on 19 Nov needed a one-hour clock correction; C09 has 38 missing pour-end records. Keep clock synchronisation checks and log missing timestamps daily.
4. **Scenario assumptions:** replay assumes the observed arrival/service pattern is representative of a normal week. Compare actual first-month results with the model before treating the targets as permanently achieved.

**Approval requested:** fund the five centre interventions above for a total first-year cost of **₹5,33,100**.

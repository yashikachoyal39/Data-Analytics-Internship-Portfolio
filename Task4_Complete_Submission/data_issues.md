# Data issues and treatment

| Issue | Raw rows / visits affected | Treatment | Effect on outputs |
|---|---:|---|---|
| Missing `token_at` at C03 on 2026-11-21 (printer paper outage; hand-written tokens) | 373 pour rows; 321 unique visits | Arrival time cannot be reconstructed reliably from the file. Excluded those 321 visits from wait metrics and all replay scenarios. C03 therefore has 6 usable evenings, not 7. | C03 P50/P90 and option scenarios use the six evenings with valid arrivals. |
| C08 collection-unit clock was one hour behind on 2026-11-19 (power cut/restart) | 303 visits on that evening; 303 negative raw waits | Added 3,600 seconds to C08 `pour_start` and `pour_end` on 2026-11-19. The shift is supported by the exact approximately -60-minute offset and the centre note. | Corrected C08 waits and service durations; no negative waits remain. |
| Missing `pour_end` at C09 on 2026-11-18 | 38 pour rows across 33 visits | Wait metrics are unaffected because they use `token_at` and first `pour_start`. For queue replay only, imputed missing pour durations using an OLS estimate from other centres, based on litres and species. | Baseline waits retain all 7 evenings. C09 service/replay scenarios include estimated service for the missing end times; treat those scenario estimates as less certain. |

## Validation checks
- After the C08 one-hour clock correction, there are no negative visit waits among records with a valid `token_at`.
- No negative pour durations remain.
- No `pour_start` timestamps remain before 17:00 after the C08 correction.
- Queue replay validation: C02 on 2026-11-17, 242 visits, one lane, 17:00 opening. Replayed waits match the logged waits exactly (mean absolute difference 0 seconds; maximum difference 0 seconds; 100% exact).
- The full-week baseline P90 uses pooled visit waits per centre and linear interpolation, as specified in `options_and_costs.md`.

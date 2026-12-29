"""queue_replay.py - replay real arrivals through a first-come-first-served queue.

Torodo Data Analytics, Task 4 helper. Shwetsar Milk Producers' Cooperative Union (fictional).
Python 3.8 or newer. Standard library only, so it also runs in Google Colab.

Why this exists
---------------
The pour log tells you when each member arrived (token time) and how long their visit kept
a lane busy. If you feed those two numbers back through a queue with a different number of
lanes, different arrival times or shorter service times, you get a fair estimate of what the
waits would have been. This is called a trace-driven replay.

How the queue works
-------------------
* Visits are served in order of arrival. Visits with the same arrival keep their input order.
* Each visit goes to the lane that becomes free first. If two lanes are free, the lower lane number wins.
* No lane starts before `open_at` (for example 17:00:00 = 61200 seconds).
* A visit keeps its lane for its whole service time (all of that member's pours).

Quick use in Python / Jupyter
-----------------------------
    import queue_replay as qr
    visits = [{"arrival": qr.hms_to_s("17:58:10"), "service": 41},
              {"arrival": qr.hms_to_s("17:58:30"), "service": 25}]
    result = qr.replay(visits, lanes=1, open_at=qr.hms_to_s("17:00:00"))
    waits_min = [r["wait"] / 60 for r in result]
    print(qr.summarise(waits_min))

Command line
------------
    python queue_replay.py --selftest
    python queue_replay.py my_visits.csv --lanes 2 --open 17:00:00

`my_visits.csv` needs two columns: `arrival` (HH:MM:SS) and `service_s` (seconds).

Important: check the helper before you trust it. Replay one real centre-day with its real
number of lanes and compare the replayed waits with the waits in the pour log.
"""
import csv
import heapq
import sys


def hms_to_s(text):
    """'18:02:11' -> 64931 seconds since midnight. Accepts 'HH:MM' too."""
    parts = [int(p) for p in str(text).strip().split(":")]
    if len(parts) == 2:
        parts.append(0)
    h, m, s = parts
    return h * 3600 + m * 60 + s


def s_to_hms(seconds):
    """64931 -> '18:02:11'."""
    seconds = int(round(seconds))
    return "%02d:%02d:%02d" % (seconds // 3600, seconds % 3600 // 60, seconds % 60)


def replay(visits, lanes=1, open_at=None):
    """Replay visits through `lanes` first-come-first-served lanes.

    visits  : list of dicts with 'arrival' (seconds since midnight) and 'service' (seconds).
    lanes   : number of lanes (1 or more).
    open_at : seconds since midnight when service may start (None = no limit).

    Returns a list (same order as `visits`) of dicts: arrival, service, start, end, wait, lane.
    """
    if lanes < 1:
        raise ValueError("lanes must be 1 or more")
    order = sorted(range(len(visits)), key=lambda i: (visits[i]["arrival"], i))
    start_floor = open_at if open_at is not None else float("-inf")
    free = [(start_floor, lane) for lane in range(1, lanes + 1)]
    heapq.heapify(free)
    out = [None] * len(visits)
    for i in order:
        arrival = float(visits[i]["arrival"])
        service = float(visits[i]["service"])
        if service < 0:
            raise ValueError("negative service time in visit %d" % i)
        lane_free_at, lane = heapq.heappop(free)
        # a lane that is already free is free *now*; pick the lowest free lane number
        if lane_free_at <= arrival:
            ready = [(lane_free_at, lane)]
            while free and free[0][0] <= arrival:
                ready.append(heapq.heappop(free))
            ready.sort(key=lambda x: x[1])
            lane_free_at, lane = ready[0]
            for other in ready[1:]:
                heapq.heappush(free, other)
        start = max(arrival, lane_free_at, start_floor)
        end = start + service
        heapq.heappush(free, (end, lane))
        out[i] = {"arrival": arrival, "service": service, "start": start, "end": end,
                  "wait": start - arrival, "lane": lane}
    return out


def percentile(values, p):
    """p-th percentile (0-100) with linear interpolation, the same rule as numpy and pandas."""
    vals = sorted(float(v) for v in values)
    if not vals:
        raise ValueError("no values")
    if len(vals) == 1:
        return vals[0]
    pos = (len(vals) - 1) * p / 100.0
    lo = int(pos)
    hi = min(lo + 1, len(vals) - 1)
    return vals[lo] + (vals[hi] - vals[lo]) * (pos - lo)


def summarise(waits):
    """Count, mean, P50, P90 and max of a list of waits (any unit)."""
    waits = list(waits)
    return {"n": len(waits), "mean": round(sum(waits) / len(waits), 2),
            "p50": round(percentile(waits, 50), 2), "p90": round(percentile(waits, 90), 2),
            "max": round(max(waits), 2)}


def _selftest():
    o = hms_to_s("17:00:00")
    v = [{"arrival": o - 300, "service": 60}, {"arrival": o, "service": 60}, {"arrival": o + 30, "service": 60}]
    r1 = replay(v, lanes=1, open_at=o)
    assert [x["wait"] for x in r1] == [300, 60, 90], r1
    r2 = replay(v, lanes=2, open_at=o)
    assert [x["wait"] for x in r2] == [300, 0, 30], r2
    assert [x["lane"] for x in r2] == [1, 2, 1], r2
    assert hms_to_s("18:02:11") == 64931 and s_to_hms(64931) == "18:02:11"
    assert percentile([1, 2, 3, 4], 50) == 2.5 and percentile([0, 10], 90) == 9.0
    print("selftest passed")


def _main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--selftest":
        _selftest()
        return 0
    path = argv[0]
    lanes = int(argv[argv.index("--lanes") + 1]) if "--lanes" in argv else 1
    open_at = hms_to_s(argv[argv.index("--open") + 1]) if "--open" in argv else None
    with open(path, newline="", encoding="utf-8") as f:
        visits = [{"arrival": hms_to_s(r["arrival"]), "service": float(r["service_s"])} for r in csv.DictReader(f)]
    res = replay(visits, lanes=lanes, open_at=open_at)
    print("lanes=%d visits=%d waits (minutes):" % (lanes, len(res)), summarise([x["wait"] / 60 for x in res]))
    return 0


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))

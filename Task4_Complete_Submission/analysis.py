"""
Rebuild the core Task 4 analysis outputs from the supplied data/ files.
Requires Python 3.9+, pandas, numpy and matplotlib.
Run from the project root: python analysis.py
"""
from pathlib import Path
import heapq
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA, OUT, CHARTS = ROOT / "data", ROOT / "outputs", ROOT / "charts"
OUT.mkdir(exist_ok=True); CHARTS.mkdir(exist_ok=True)

def seconds(value):
    if pd.isna(value) or str(value).strip() == "":
        return np.nan
    parts = [int(x) for x in str(value).split(":")]
    if len(parts) == 2: parts.append(0)
    return parts[0]*3600 + parts[1]*60 + parts[2]

def replay(arrivals, services, lanes, open_at=17*3600):
    order = sorted(range(len(arrivals)), key=lambda i: (arrivals[i], i))
    free = [(open_at, lane) for lane in range(1, lanes+1)]
    heapq.heapify(free); waits = [0.0]*len(arrivals)
    for i in order:
        free_at, lane = heapq.heappop(free)
        if free_at <= arrivals[i]:
            ready = [(free_at, lane)]
            while free and free[0][0] <= arrivals[i]:
                ready.append(heapq.heappop(free))
            ready.sort(key=lambda x: x[1]); free_at, lane = ready[0]
            for item in ready[1:]: heapq.heappush(free, item)
        start = max(arrivals[i], free_at, open_at)
        waits[i] = start-arrivals[i]
        heapq.heappush(free, (start+services[i], lane))
    return np.asarray(waits)/60

def week_replay(group, lanes, open_at=17*3600, seed=0, compliance=None, service_extra=0):
    rng = np.random.default_rng(seed); all_waits = []
    for _, day in group.groupby("date"):
        day = day.sort_values("arrival").reset_index(drop=True)
        arrivals = day.arrival.to_numpy(float)
        services = day.service.to_numpy(float)
        if compliance is not None:
            change = rng.random(len(day)) < compliance
            slot = rng.integers(0, 5, size=len(day))
            scheduled = 17*3600 + slot*1800 + rng.random(len(day))*1800
            arrivals = np.where(change, scheduled, arrivals)
        if service_extra:
            services = np.maximum(0, services-service_extra*day.n_pours.to_numpy(float))
        all_waits.extend(replay(arrivals, services, lanes, open_at).tolist())
    return np.asarray(all_waits)

def main():
    pour = pd.read_csv(DATA/"pour_log_evening_16-22nov2026.csv")
    survey = pd.read_csv(DATA/"member_survey_oct2026.csv")
    frame = pd.read_csv(DATA/"member_frame_oct2026.csv")
    centres = pd.read_csv(DATA/"centres_evening.csv")
    for col in ["token_at", "pour_start", "pour_end"]:
        pour[col+"_s"] = pour[col].map(seconds)
    # C08 collection-unit clock was one hour behind on 19 Nov.
    mask = (pour.centre_code=="C08") & (pour.date=="2026-11-19")
    pour.loc[mask, ["pour_start_s","pour_end_s"]] += 3600
    # Impute only missing pour-end durations for queue replay, trained on other centres.
    pour["duration_s"] = pour.pour_end_s-pour.pour_start_s
    train = pour.dropna(subset=["duration_s"])
    # Lightweight OLS through numpy: duration = intercept + litres + buffalo indicator.
    train_other = train[train.centre_code!="C06"]
    X = np.column_stack([np.ones(len(train_other)), train_other.litres,
                         (train_other.species=="cow").astype(float)])
    beta = np.linalg.lstsq(X, train_other.duration_s, rcond=None)[0]
    Xall = np.column_stack([np.ones(len(pour)), pour.litres,
                            (pour.species=="cow").astype(float)])
    pred = Xall @ beta
    missing_end = pour.pour_end_s.isna()
    pour.loc[missing_end,"pour_end_s"] = pour.loc[missing_end,"pour_start_s"] + pred[missing_end]
    # Visit = one centre/date/token. First start defines wait; last end defines service.
    rows=[]
    for (c,d,t), g in pour.groupby(["centre_code","date","token_no"], sort=False):
        g=g.sort_values("pour_start_s")
        rows.append({"centre_code":c,"date":d,"token_no":t,
                     "arrival":g.token_at_s.iloc[0],
                     "first_start":g.pour_start_s.min(),
                     "service":g.pour_end_s.max()-g.pour_start_s.min(),
                     "n_pours":len(g),"litres":g.litres.sum()})
    visits=pd.DataFrame(rows)
    visits["wait_s"]=visits.first_start-visits.arrival
    valid=visits[visits.arrival.notna() & (visits.wait_s>=0)].copy()
    valid["wait_min"]=valid.wait_s/60
    # Baseline table.
    centre_meta=centres.set_index("centre_code")
    sums=[]
    for c in centres.centre_code:
        allc=visits[visits.centre_code==c]
        g=valid[valid.centre_code==c]
        b=g.assign(bin=(g.arrival//1800).astype(int)*1800).groupby("bin").size()
        busy=int(b.idxmax())
        sums.append({"centre_code":c,"lanes_now":int(centre_meta.loc[c,"lanes_now"]),
          "evenings_used":g.date.nunique(),"visits_per_evening":len(allc)/7,
          "pours_per_evening":len(pour[pour.centre_code==c])/7,
          "average_wait_min":g.wait_min.mean(),"longest_wait_min":g.wait_min.max(),
          "wait_p50_min":g.wait_min.quantile(.5),"wait_p90_min":g.wait_min.quantile(.9),
          "share_waiting_over_30_min_pct":(g.wait_min>30).mean()*100,
          "busiest_30_min_start":f"{busy//3600:02d}:{busy%3600//60:02d}",
          "meets_target":"YES" if g.wait_min.quantile(.9)<=20 else "NO"})
    summary=pd.DataFrame(sums)
    mean_service = pour.assign(observed_duration=pour.duration_s).groupby("centre_code").observed_duration.mean()
    summary["mean_service_per_pour_s"] = summary.centre_code.map(mean_service)
    summary["data_issue_note"] = summary.centre_code.map({
      "C03":"21 Nov excluded: token_at missing (printer paper outage)",
      "C08":"19 Nov pour clock corrected +1h (power cut/restart)",
      "C09":"18 Nov has 38 missing pour_end values; waits retained"
    }).fillna("")
    summary = summary[["centre_code","lanes_now","evenings_used","visits_per_evening",
      "pours_per_evening","mean_service_per_pour_s","wait_p50_min","wait_p90_min",
      "share_waiting_over_30_min_pct","busiest_30_min_start","meets_target",
      "data_issue_note","average_wait_min","longest_wait_min"]]
    summary.to_csv(OUT/"centre_wait_summary.csv",index=False)
    valid[["centre_code","date","token_no","arrival","first_start","wait_min","n_pours","litres"]].to_csv(OUT/"visit_waits.csv",index=False)
    # Survey weighting.
    q3map={"1":"1","strongly disagree":"1","2":"2","disagree":"2","3":"3","not sure":"3",
           "4":"4","agree":"4","5":"5","strongly agree":"5","dk":"DK","don't know":"DK"}
    survey["q3"]=survey.q3_would_use_fixed_slot.astype(str).str.strip().str.lower().map(q3map).fillna("DK")
    n=survey.groupby(["centre_code","herd_band"]).size().rename("respondents").reset_index()
    survey=survey.merge(n,on=["centre_code","herd_band"]).merge(frame,on=["centre_code","herd_band"])
    survey["weight"]=survey.members/survey.respondents
    survey["litre_weight"]=survey.weight*survey.avg_evening_litres_oct
    survey["valid_q3"]=survey.q3!="DK"
    survey["accept"]=survey.q3.isin(["4","5"])
    survey["compliant"]=survey.accept & (survey.q5_phone.str.lower()!="no phone")
    def rate(g, flag, weight):
        g=g[g.valid_q3]
        return (g.loc[g[flag],weight].sum()/g[weight].sum()) if len(g) else np.nan
    overall=pd.DataFrame([
      ["respondents",len(survey)],["valid_q3",survey.valid_q3.sum()],
      ["q3_accept_unweighted_pct",survey.loc[survey.valid_q3,"accept"].mean()*100],
      ["q3_accept_member_weighted_pct",rate(survey,"accept","weight")*100],
      ["q3_accept_litre_weighted_pct",rate(survey,"accept","litre_weight")*100],
      ["slot_compliance_member_weighted_pct",rate(survey,"compliant","weight")*100],
      ["no_phone_pct",(survey.q5_phone.str.lower()=="no phone").mean()*100]],columns=["metric","value"])
    overall.to_csv(OUT/"survey_overall.csv",index=False)
    # Centre-level survey metrics.
    out=[]
    for c,g in survey.groupby("centre_code"):
        out.append({"centre_code":c,"respondents":len(g),"valid_q3":g.valid_q3.sum(),
          "q3_accept_unweighted_pct":g.loc[g.valid_q3,"accept"].mean()*100,
          "q3_accept_member_weighted_pct":rate(g,"accept","weight")*100,
          "q3_accept_litre_weighted_pct":rate(g,"accept","litre_weight")*100,
          "slot_compliance_member_weighted_pct":rate(g,"compliant","weight")*100,
          "no_phone_pct":(g.q5_phone.str.lower()=="no phone").mean()*100})
    survey_c=pd.DataFrame(out); survey_c.to_csv(OUT/"survey_by_centre.csv",index=False)
    # Estimate C06 manual-entry delay from residual median.
    c6=pour[(pour.centre_code=="C06") & pour.duration_s.notna()].copy()
    X6=np.column_stack([np.ones(len(c6)),c6.litres,(c6.species=="cow").astype(float)])
    c6_extra=float(np.median(c6.duration_s-X6@beta))
    # Prepare replay visit data; C03 21 Nov has no token_at and is excluded.
    v=valid.copy()
    compliance=dict(zip(survey_c.centre_code,survey_c.slot_compliance_member_weighted_pct/100))
    members=dict(zip(centres.centre_code,centres.members_registered))
    lanes=dict(zip(centres.centre_code,centres.lanes_now))
    space=dict(zip(centres.centre_code,centres.space_for_extra_lane))
    scenarios=[]
    for c in centres.centre_code:
        g=v[v.centre_code==c].copy()
        base=week_replay(g.rename(columns={"arrival":"arrival","service":"service"}),lanes[c])
        if np.quantile(base,.9)<=20: continue
        options=["A","B","D"] + (["C"] if c=="C06" else [])
        for op in options:
            if op=="A" and (lanes[c]!=1 or space[c]!="yes"): continue
            if op=="B":
                sims=[np.quantile(week_replay(g,lanes[c],seed=i,compliance=compliance[c]),.9) for i in range(100)]
                p90=float(np.mean(sims)); repeats=100
                cost=15000+18000+0.25*52*members[c]
            elif op=="A":
                p90=float(np.quantile(week_replay(g,lanes[c]+1),.9)); repeats=1; cost=223000
            elif op=="C":
                p90=float(np.quantile(week_replay(g,lanes[c],service_extra=c6_extra),.9)); repeats=1; cost=12000
            else:
                p90=float(np.quantile(week_replay(g,lanes[c],open_at=16*3600+1800),.9)); repeats=1; cost=24000
            scenarios.append({"centre_code":c,"scenario":op,"options_used":op,"p90_wait_min":p90,
              "meets_target":p90<=20,"year1_cost_inr":cost,"repeats":repeats,
              "assumption_note":f"compliance {compliance[c]:.1%}; 100 runs" if op=="B" else f"manual entry reduction {c6_extra:.2f}s/pour" if op=="C" else ""})
    pd.DataFrame(scenarios).to_csv(OUT/"scenario_results.csv",index=False)
    # Charts.
    plt.figure(figsize=(9,5)); plt.bar(summary.centre_code,summary.average_wait_min)
    plt.ylabel("Average wait (minutes)"); plt.title("Average evening wait by centre")
    plt.tight_layout(); plt.savefig(CHARTS/"average_wait_by_centre.png",dpi=160); plt.close()
    slow=summary.sort_values("wait_p90_min",ascending=False).iloc[0].centre_code
    g=valid[valid.centre_code==slow].copy()
    g["bin"]=(g.arrival//1800).astype(int)*1800
    counts=g.groupby("bin").size()
    labels=[f"{int(x//3600):02d}:{int(x%3600//60):02d}" for x in counts.index]
    plt.figure(figsize=(9,5)); plt.bar(labels,counts.values)
    plt.xlabel("30-minute arrival period"); plt.ylabel("Visits")
    plt.title(f"{slow} arrivals by half-hour"); plt.tight_layout()
    plt.savefig(CHARTS/"slowest_centre_arrivals.png",dpi=160); plt.close()
    print("Core outputs rebuilt in outputs/ and charts/.")

if __name__=="__main__":
    main()

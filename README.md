# 🏭 Inspection Line Root-Cause Analysis: Why Night-Shift Parts Went Uninspected

![Python](https://img.shields.io/badge/Python-pandas%20%7C%20matplotlib-3776AB?logo=python&logoColor=white)
![Method](https://img.shields.io/badge/Method-Root%20Cause%20%7C%205%20Whys%20%7C%20Fishbone-C0392B)
![Tests](https://img.shields.io/badge/data%20integrity%20tests-8%20passing-2ea44f)

**Context:** Little Panda Quality Inspection (LPQI) inspects auto parts for suppliers before they can be sold. This is a Conestoga College operations case study (INFO8136, Case Study 2) with 29 days of production data from December 2023.

**My assignment:** Inspection Line A · Shift 3 (night) · Tuesday to Saturday · **capacity**

**Question:** On which nights did Shift 3 fail to inspect all its parts, and why?

---

## 🔑 Answer in one paragraph

Over 20 night shifts, **76 parts were left uninspected, all on 3 nights**: Dec 16, 29 and 30. All three were **ball joint nights**, where the crew's practical ceiling is **462 parts**, compared with over 1,000 for tie rods. On each failed night, the uninspected count equals *workload − 462* exactly. Received volume was normal. What tipped those nights over was **carry-over from the day shifts**, which left 2,830 parts uninspected across the month. **One extra inspector on high-carry-over ball joint nights would have cleared every failure.**

---

## 📊 The evidence

### 1. All failures were ball joint nights
![Shift 3 workload](images/shift3_workload.png)

### 2. A hard ceiling: work above 462 parts was always left behind
![Ball joint ceiling](images/ball_joint_ceiling.png)

| Night | Received | Carry-over | Workload | Inspected | Left uninspected |
|---|---|---|---|---|---|
| Sat Dec 16 | 310 | 155 | 465 | 462 | **3** |
| Fri Dec 29 | 256 | 254 | 510 | 462 | **48** |
| Sat Dec 30 | 344 | 143 | 487 | 462 | **25** |

### 3. The backlog starts on the day shift
![Backlog by shift](images/backlog_by_shift.png)

Supplier deliveries peak during the day (on Tuesday to Saturday, about 774 parts per Shift 1 on average, compared with 577 on Shift 3), so Shift 1 alone left **1,813 parts** for later shifts. On Dec 29, Shift 1 ran ball joints with only 5 inspectors and left 123 parts, and Shift 2 left 131 more.

### 4. Root-cause fishbone
![Fishbone](images/fishbone_root_cause.png)

### 5 Whys

1. **Why** were 48 parts left uninspected on Dec 29? → Shift 3 had 510 parts of work but can inspect at most 462 ball joints.
2. **Why** 510? → 254 parts were carried over from Shifts 1 and 2, on top of 256 received.
3. **Why** so much carry-over? → Shift 1 received 466 ball joints with 5 inspectors (plan: 420), and Shift 2 received 1,041 tie rods against a capacity of 875.
4. **Why** wasn't extra night staff added? → Capacity is planned per product in parts, with no rule linking day-shift carry-over to night staffing.
5. **Why** no rule? → Backlog isn't tracked until the night ends, so nobody sees it coming. **Root cause: no workload-based staffing trigger.**

---

## 💡 Recommendations

| # | Recommendation | Evidence |
|---|---|---|
| 1 | **Carry-over trigger:** if *expected receipts + day-shift carry-over > 462* on a ball joint night, add one inspector (+77 parts) | Would have cleared all 3 failures (largest shortfall: 48) |
| 2 | **Plan capacity in inspection minutes, not parts** | The same crew handles 1,050 tie rods or only 420 ball joints |
| 3 | **Fix the source:** align Shift 1 staffing with supplier delivery peaks | Shift 1 left 1,813 parts, more than Shifts 2 and 3 combined |
| 4 | **Flag backlog at the end of Shift 2** on a dashboard | Failures are fully predictable once Shift 2 ends |
| 5 | **Watch end-of-week ball joint nights** | All 3 failures were on a Friday or Saturday |

**Quality isn't the problem:** the pass rate was 95.4%, nearly identical for both products. **Direct cost is small** (up to about $5,400 of supplier sales delayed). The real risk is the lack of early warning.

---

## 🧪 How I validated the data

Before analysing anything, 8 automated tests (`tests/test_metrics.py`) confirm that:

- the data covers 29 days × 3 shifts, with no gaps
- **flow balance:** received + carry-over = inspected + not inspected, for every night
- Shift 3's carry-over **equals exactly** what Shifts 1 and 2 left uninspected that day
- parts passed never exceed parts inspected, so the pass rate stays between 0% and 100%
- the day of week (blank in the source) is rebuilt correctly

---

## 🔁 What I corrected from my original coursework presentation

When I revisited my original Case Study 2 deck, I found errors that reached my recommendations. I'm listing them here because catching them is part of the work:

| Original claim | What was wrong | Corrected |
|---|---|---|
| Pass rate above 100% on some shifts | Divided passed parts by *received* parts only, ignoring carried-over parts that were also inspected | Pass rate = passed ÷ total inspected: **95.4%** |
| "Week 50 had the highest **profit loss** ($47,973)" | That figure was the suppliers' *possible profit*, not a loss | Uninspected parts delay at most about $5.4K of sales |
| "Dec 29 & 30 had 96% of the **week's** backlog" | They were 100% of that week's backlog and 96% of the **whole period's** | 73 of 76 uninspected parts |
| "Underutilisation, especially Dec 15, 29–30" | Those nights were at or **over** capacity (107–110%) | The real issue is over-demand on ball joint nights |
| Root cause: "inspection team overloaded" | Correct symptom, not a root cause | Root cause: no staffing trigger linked to day-shift carry-over |

---

## 📁 Repository structure

```
├── notebooks/inspection_backlog_analysis.ipynb   # full analysis with outputs
├── src/metrics.py                                # metric definitions and loading
├── tests/test_metrics.py                         # 8 data integrity checks
├── docs/data_requirements_interaction_1A.md      # Case Study 1: data collection plan I designed
├── data/README.md                                # why the dataset isn't included
└── images/                                       # charts
```

**Data note:** the case study dataset is copyright Conestoga College and is not redistributed here. See [`data/README.md`](data/README.md). The code, analysis and findings are my own.

## ▶️ Run it (with the course dataset)

```bash
pip install pandas openpyxl matplotlib seaborn pytest
# place 8136_CS2_DataSet_D.xlsx in data/
pytest -q
jupyter notebook notebooks/inspection_backlog_analysis.ipynb
```

## ⚠️ Limitations

- One month of data, so month-end effects can't be separated from seasonality.
- The product mix of carried-over parts isn't recorded, so delayed sales are a range.
- The 462-part ceiling is observed on 3 nights. It's consistent, but more data would confirm it.

---

**Neerav Shreemali** · [Portfolio](https://neerav-shreemali.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/neerav-shreemali-75333b152/) · [GitHub](https://github.com/NeeravShreemali-Data)

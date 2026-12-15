# Road Safety and Traffic Accident Analysis in Canada

**MBAI5300 · Topic 10 · Group 15**
Wittney Mike-Nwoke · Ayo Siji-Mabeweje · Vedant Bhaveshkumar Sargara

An analysis of ten years (2011–2020) of police-reported traffic collisions in Canada, using Transport Canada's National Collision Database (NCDB). The project merges the yearly data files into one clean dataset, checks it against Transport Canada's official published totals, and answers four research questions about trends, timing, road conditions and who is most at risk.

---

## Research questions

| # | Question |
|---|----------|
| RQ1 | How did fatal and injury collision counts, and fatalities relative to registered vehicles, change from 2011 to 2020? |
| RQ2 | When do collisions happen most, and how do fatal-collision proportions differ by month, weekday and hour? |
| RQ3 | How are weather, road surface and road alignment associated with the share of collisions that are fatal? |
| RQ4 | Which vehicle and road-user attributes show the strongest associations with individual injury severity? |

---

## Data

**Source:** [National Collision Database (NCDB)](https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a), Transport Canada, Open Government Portal. The NCDB contains all police-reported motor vehicle collisions on public roads in Canada that resulted in an injury or a death.

**Files used:** one file per year, 2011–2020 (`y_2011.xlsx` … `y_2019.xlsx`, `y_2020.csv`). In total there are about 2.93 million person-level rows covering about 1.14 million collisions.

**Official figures for validation:** *Canadian Motor Vehicle Traffic Collision Statistics: 2021* (Transport Canada). The yearly totals and registered-vehicle counts are typed into the notebook.

The data files are **not included** in this repository. Download them from the link above.

---

## How to run

1. **Install the required packages** (Python 3.10 or later):
   ```bash
   pip install pandas numpy matplotlib seaborn scipy openpyxl
   ```
   Optional: `pip install python-calamine` makes loading the Excel files about 10× faster.

2. **Put the data files in a folder called `Data`** next to the notebook:
   ```
   project/
   ├── Programming_Final_Project.ipynb
   ├── README.md
   └── Data/
       ├── y_2011.xlsx
       ├── y_2012.xlsx
       ├── ...
       └── y_2020.csv
   ```

3. **Open the notebook and run all cells** (*Kernel → Restart & Run All*). The first cell prints the files it found in `Data/`. If that list is empty, check the folder name and location.

Loading all ten files takes a few minutes. Expect the session to use a few gigabytes of memory.

---

## What the notebook does

**Stage 1 – Ingestion and merging**
- Loads every `y_*` file in `Data/`. It picks up extra years automatically if they are added.
- Renames the French column headers in the 2011 file to their English equivalents.
- Removes leading zeros from the numeric codes in the 2020 CSV, so that `01` and `1` count as the same category.
- Checks that every file has the expected columns before stacking them.

**Stage 2 – Cleaning, validation and restructuring**
- Structural checks: each collision should have one consistent set of collision-level values, and each person should appear only once.
- A heatmap shows how often each field is unknown or not provided, by year.
- Every collision gets a "fingerprint" so that identical records appearing in more than one year can be found (see the data note below).
- Reconciles collision and fatality counts against Transport Canada's official totals.
- Builds two analysis tables:
  - `collisions`: one row per collision, used for RQ1–RQ3.
  - `persons`: one row per person with a known injury outcome, used for RQ4.

**Stage 3 – Analysis**
- RQ1: yearly trends, and fatalities per 100,000 registered vehicles.
- RQ2: collision counts and the percentage that were fatal, by month, weekday and hour, plus a weekday × hour heatmap.
- RQ3 and RQ4: chi-square tests with **Cramér's V** as the effect size. Because the dataset has over a million rows, almost every difference is "statistically significant", so we focus on how large the effect is.
- A sensitivity check re-computes the yearly figures with the matching records removed.

---

## Key findings

- **RQ1:** Injury collisions fell about 16% from 2011 to 2019, then a further 24% in 2020 during the pandemic. Fatal collisions fell much less, so the share of collisions that were fatal reached a decade high of 2.0% in 2020. Fatalities per 100,000 registered vehicles fell about 25% over the period.
- **RQ2:** Collisions are most common during the afternoon commute, on Fridays, and from summer through December. They are most likely to be fatal between midnight and 5 a.m., on weekends and in July. Night-time collisions are 3–4× as likely to be fatal as rush-hour collisions.
- **RQ3:** Road alignment matters more than weather: collisions on curves are about 2.5× as likely to be fatal as those on straight, level roads. Rain, snow and ice are associated with *lower* fatal shares than clear weather, possibly because drivers slow down. All of these effect sizes are small.
- **RQ4:** Vehicle type, road-user class and safety-device use show the strongest associations. Motorcyclists and pedestrians are much more likely to be killed than vehicle occupants. Light-duty vehicle occupants using no safety device were killed about 19× as often as those using one.

All results are associations in observational data, not proof of cause and effect.

---

## Data note: matching records across years

About 6.8% of collisions have a record with identical values in at least one other year, mostly in 2019 and 2020. The matches are more common among complex, many-person crashes, which suggests they are unlikely to be pure coincidence. However, we could not confirm from Transport Canada's documentation why they exist, so we treat them as matching records of uncertain origin, not confirmed duplicates.

The main analysis keeps all records, because that is what reproduces the official totals. Removing the matching records barely changes the yearly fatal shares, but it does lower the 2019–2020 collision counts.

---

## Limitations

- Only police-reported injury and fatal collisions are included. Collisions with property damage only are not, and some provinces under-report.
- There are no province or city fields, so the analysis is national only.
- Unknown and not-provided codes are not random: they vary by field and by year.
- Registered vehicles is a rough measure of exposure, because it does not capture distance driven.
- 2020 is an unusual year because of pandemic travel restrictions.
- The planned years 2010 and 2021 were not available in our data files.

---

## Tools

Python · pandas · NumPy · Matplotlib · seaborn · SciPy

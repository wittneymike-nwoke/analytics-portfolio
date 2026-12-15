# Road Safety and Traffic Accident Analysis in Canada

**Python & statistical analysis · Collaborative academic project · MBAI 5300G · Group 15 · 2026**

Wittney Mike-Nwoke, Ayo Siji-Mabeweje and Vedant Bhaveshkumar Sargara

![2019–2020 collision comparison](road-safety-overview.svg)

## The question

Does a decline in reported collisions necessarily mean that Canadian roads are safer? Our team analysed ten years of police-reported injury and fatal collisions (2011–2020) to distinguish collision frequency from the severity of outcomes and identify priorities for road-safety planning.

## Data and analytical approach

| Measure | Scope |
| --- | ---: |
| Raw person-related rows | 2,927,297 |
| Collision-level cases | 1,135,542 |
| Valid person-level injury outcomes | 2,717,001 |
| Annual source files | 10 |

- Combined annual Excel and CSV files using Python and pandas, harmonizing French and English headers and zero-padded category codes.
- Checked schemas, missingness and repeated identifiers; constructed separate collision- and person-level tables to avoid inflating collision counts.
- Investigated matching records across years through content fingerprints, reconciled results with official Transport Canada statistics and ran sensitivity checks.
- Used grouping, cross-tabulations, chi-square tests, Cramér's V, Wilson intervals and visualizations to investigate trends, timing, environmental conditions and injury severity.

## Findings

- **Trends:** Injury collisions declined 15.8% between 2011 and 2019, then 23.9% in 2020. Fatal collisions fell only 1.1% in 2020, increasing the fatal share from 1.55% to 2.00%.
- **Timing:** Collision volume peaked at 4 p.m., but the fatal proportion was highest at 2 a.m. (4.14%, compared with 0.92% at 8 a.m.).
- **Road conditions:** Curves had fatal shares of 3.03–3.23%, compared with 1.24% on straight, level roads. Alignment was more strongly associated with severity than surface or weather, although all three associations were weak.
- **Road users:** Vehicle type, road-user class and safety-device use had the strongest associations with individual injury severity. Among light-duty occupants with known safety-device status, recorded fatality proportions were 6.92% without a device and 0.37% with one.

## Data quality and professional judgment

Matching cross-year fingerprints appeared in 77,421 collision records (6.8%). These matches were not confirmed duplicates. The team retained the published records in the main analysis after reconciling annual fatalities and fatal-collision totals with official figures. Removing matching records in a sensitivity analysis substantially changed collision counts, but annual fatal shares changed by at most 0.04 percentage points.

## Implications and limitations

Monitor collision counts and fatal proportions together; investigate severe overnight outcomes separately from high-volume commuting periods; review road geometry and support safety-device use. These are descriptive associations, not causal findings or estimates of risk per journey. The national data lack traffic-exposure and reliable regional identifiers; registered vehicles are an imperfect exposure measure.

## Tools and data

Python · pandas · NumPy · Matplotlib · Seaborn · SciPy · Jupyter Notebook

- [Transport Canada — National Collision Database](https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a)
- [Canadian Motor Vehicle Traffic Collision Statistics: 2021](https://tc.canada.ca/en/road-transportation/statistics-data/canadian-motor-vehicle-traffic-collision-statistics-2021/canadian-motor-vehicle-traffic-collision-statistics-2021)

## Project deliverables

- [Python Jupyter notebook](Programming_Final_Project.ipynb)
- [Final research report (PDF)](road-safety-report.pdf)
- [Final presentation (PowerPoint)](road-safety-presentation.pptx)
- [Technical documentation and setup](technical-readme.md)

The annual raw data files are available from the source dataset above rather than duplicated in this repository.

## Attribution

This case study summarizes collaborative coursework by Group 15 for Programming and Data Processing at Ontario Tech University. Findings and methods are attributed to the team; individual responsibilities are not specified in the submitted report. The overview graphic is a portfolio adaptation of the team's reported results.

[Back to portfolio](../../README.md)

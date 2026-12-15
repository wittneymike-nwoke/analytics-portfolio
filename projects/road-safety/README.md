# Road Safety and Traffic Accident Analysis in Canada

Programming and Data Processing (MBAI 5300G) | Group 15

Wittney Mike-Nwoke, Ayo Siji-Mabeweje and Vedant Bhaveshkumar Sargara

## About the project

For this group project, we examined road collisions in Canada from 2011 to 2020. Our main question was whether a reduction in the number of accidents also meant a reduction in their severity.

We used ten annual files from Transport Canada's National Collision Database, containing 2,927,297 raw records. After preparing the data, we worked with 1,135,542 collision records and 2,717,001 valid person-level injury outcomes.

![Injury collisions and fatal collision percentages in 2019 and 2020](road-safety-overview.svg)

## What we did

- Cleaned and combined Excel and CSV files in Python.
- Separated collision records from individual injury records so that the same collision was not counted several times.
- Compared collision patterns by year, time of day, weather, road conditions and road-user characteristics.
- Used chi-square tests and Cramér's V to examine associations with severity.

One challenge was that some collision records had identical content in different years. We found 77,421 cross-year matching records. Rather than assume they were duplicates, we compared our results with published Transport Canada statistics and tested how excluding matches affected the findings. Fatal collision proportions changed by no more than 0.04 percentage points across the years.

## What we found

- Injury collisions fell by 23.9% in 2020, while fatal collisions fell by only 1.1%. The fatal share increased from 1.55% to 2.00%.
- The highest number of collisions occurred at 4 p.m., but the highest fatal proportion occurred at 2 a.m.
- Road alignment had a stronger association with collision severity than weather or road surface, although the associations were weak.
- Vehicle type, road-user class and safety-device use had the strongest associations with individual injury severity.

The analysis showed why it is important to look at both the number of accidents and their outcomes. It does not establish what causes a fatal collision or measure the risk of crashing per journey.

## Project files

- [Python notebook](Programming_Final_Project.ipynb)
- [Final report (PDF)](road-safety-report.pdf)
- [Final presentation (PowerPoint)](road-safety-presentation.pptx)
- [Technical documentation](technical-readme.md)

**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn and SciPy.

**Data:** [Transport Canada National Collision Database](https://open.canada.ca/data/en/dataset/1eb9eba7-71d1-4b30-9fb1-30cbdab7e63a) and [Canadian Motor Vehicle Traffic Collision Statistics: 2021](https://tc.canada.ca/en/road-transportation/statistics-data/canadian-motor-vehicle-traffic-collision-statistics-2021/canadian-motor-vehicle-traffic-collision-statistics-2021). The original annual data files are available from Transport Canada.

This was a collaborative academic project. The chart above summarizes results from the group's original report.

[Back to portfolio](../../README.md)

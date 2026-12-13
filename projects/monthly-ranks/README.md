# Campaign response rate versus subscription volume

March ranked first by response rate but tenth by subscription count. May ranked last by rate and first by count. The difference is scale: March recorded 248 subscriptions from 477 records (51.99%), while May recorded 925 from 13,766 (6.72%).

![Monthly ranks with March in green and May in orange](results/ranks.svg)

The [full table](results/months.csv) covers 45,211 records and 5,289 subscriptions. The pooled rate is 11.70%. Month labels group records across the sample; differences in audience and contact mix can affect the rankings. These figures alone cannot establish a seasonal effect.

## Reproduce the analysis

From this directory, using Python 3.10+ with SQLite window functions:

    python run.py ../../results/segment_summary.csv
    python chart.py
    python -m unittest -v

The [input](../../results/segment_summary.csv) contains several breakdowns of the same campaign. Only rows labelled month enter the query, so each record contributes once. The script recalculates rates from counts and rejects duplicate month labels, nonpositive record counts and impossible subscription totals.

## Read the results

The [SQL query](monthly.sql) uses descending RANK for both measures, with shared ranks for ties. A positive rank_gap means the month ranks better by rate than by volume. The gap_pp column measures percentage points above or below the pooled response rate. Subscription share divides monthly subscriptions by all subscriptions and is blank when the total is zero.

The CSV supports any number of months. The chart expects twelve months with no tied ranks and reads the default results directory.

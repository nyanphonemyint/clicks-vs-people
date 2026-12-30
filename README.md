# Clicks vs people: how many enquiries are real?

A website button was clicked 44 times in one day. It looks like a great day, until you see that 2 people made 41 of those clicks.

This project uses SQL to answer one question: **when a dashboard says enquiries went up, did more customers really get in touch?**

The idea comes from my internship, where I tracked enquiries across many websites and learned that clicks can mislead. **All data here is invented.** The five websites do not exist.

![Clicks, people and real enquiries for each website](results/chart.png)

## What I found

- **One "great day" was mostly two people.** On 22 October, pottery-studio had 44 clicks against an average of 3 a day. Two visitors made 41 of them.
- **Counting people helps, but it does not catch spam.** yoga-studio had 248 different visitors, yet its inbox held 93 real enquiries and 88 spam messages.
- **The ranking changes.** yoga-studio is 3rd by clicks and 4th by real enquiries. music-lessons has fewer clicks and more customers.

**My advice to a manager:** report people instead of clicks, and check the total against the inbox before making a decision.

## The queries

| File | Question | SQL used |
| --- | --- | --- |
| [01_overview](sql/01_overview.sql) | How different are clicks and people? | `COUNT DISTINCT`, `GROUP BY` |
| [02_spikes](sql/02_spikes.sql) | Which days look unusual? | CTEs, `JOIN` |
| [03_heavy_clickers](sql/03_heavy_clickers.sql) | Who is behind the spike? | Window functions |
| [04_clicks_people_inbox](sql/04_clicks_people_inbox.sql) | How many enquiries were real? | `CASE WHEN`, `JOIN` |
| [05_ranking_change](sql/05_ranking_change.sql) | Does the best website change? | `RANK` |

The answer to each query is saved in [results](results).

## Run it yourself

You need Python 3.

```
pip install matplotlib
python make_data.py
python run.py
```

`make_data.py` creates the two data files. `run.py` loads them into SQLite, runs every query, and saves the results and the chart.

## Limits

The problems in this data were planted, so the project shows a method, not a finding about real websites. A visitor ID is also not a perfect count of people, because one person can use two devices.

Built with Python, SQLite and matplotlib, with help from AI.

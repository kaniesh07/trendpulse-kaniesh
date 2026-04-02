# TrendPulse — What's Actually Trending Right Now

A 4-part data pipeline that fetches trending stories from HackerNews,
cleans and analyses the data, and visualises the results.

---

## Pipeline Overview
```
Task 1              Task 2                Task 3                  Task 4
task1_data      →   task2_data        →   task3_analysis      →   task4_visualization
_collection.py      _processing.py        .py                     .py

Fetch JSON          Clean CSV             NumPy / Pandas          Matplotlib Charts
from HN API         with Pandas           Statistics              PNG Outputs
```

---

## Project Structure
```
trendpulse-<name>/
│
├── task1_data_collection.py     # Fetches stories from HackerNews API
├── task2_data_processing.py     # Cleans raw JSON and saves as CSV
├── task3_analysis.py            # Statistical analysis with NumPy & Pandas
├── task4_visualization.py       # Generates charts and dashboard
│
├── data/
│   ├── trends_YYYYMMDD.json     # Raw collected data (Task 1 output)
│   ├── trends_clean.csv         # Cleaned data (Task 2 output)
│   └── trends_analysed.csv      # Analysed data with new columns (Task 3 output)
│
└── outputs/
    ├── chart1_top_stories.png   # Top 10 stories by score
    ├── chart2_categories.png    # Stories per category
    ├── chart3_scatter.png       # Score vs Comments scatter plot
    └── dashboard.png            # Combined dashboard (Bonus)
```

---

## Note on .gitignore

This repository intentionally does **not** include a `.gitignore` file.

The `data/` and `outputs/` folders — including the collected JSON,
cleaned CSV, and visualisation PNG files — are committed to the repository
on purpose so that the evaluator can review the actual pipeline output
without having to run the scripts locally.

---

## Requirements

- Python 3.10+
- requests
- pandas
- numpy
- matplotlib

Install all dependencies with:
```bash
pip install requests pandas numpy matplotlib
```

---

## How to Run

Run each task in order. Each task depends on the output of the previous one.
```bash
# Task 1 — Fetch trending stories from HackerNews and save as JSON
python task1_data_collection.py

# Task 2 — Clean the raw JSON and save as CSV
python task2_data_processing.py

# Task 3 — Run statistical analysis and add new columns
python task3_analysis.py

# Task 4 — Generate charts and save as PNG files
python task4_visualization.py
```

---

## Task Summaries

### Task 1 — Data Collection (`task1_data_collection.py`)
- Fetches the top 1500 story IDs from the HackerNews Firebase API
- Assigns each story to one of 5 categories based on title keywords:
  `technology`, `worldnews`, `sports`, `science`, `entertainment`
- Collects up to 40 stories per category (200 max)
- Saves results to `data/trends_YYYYMMDD.json`

### Task 2 — Data Cleaning (`task2_data_processing.py`)
- Loads the raw JSON into a Pandas DataFrame
- Removes duplicates, null values, and low-quality stories (score < 5)
- Fixes data types and strips whitespace from titles
- Saves cleaned data to `data/trends_clean.csv`

### Task 3 — Analysis (`task3_analysis.py`)
- Loads `trends_clean.csv` and explores the data
- Uses NumPy to compute mean, median, standard deviation, max, and min scores
- Adds two new columns: `engagement` and `is_popular`
- Saves the enriched DataFrame to `data/trends_analysed.csv`

### Task 4 — Visualisation (`task4_visualization.py`)
- **Chart 1** — Horizontal bar chart of top 10 stories by score
- **Chart 2** — Bar chart of story count per category
- **Chart 3** — Scatter plot of score vs comments (coloured by popularity)
- **Bonus** — Combined dashboard saved as `outputs/dashboard.png`

---

## Data Source

[HackerNews Firebase API](https://hacker-news.firebaseio.com/v0/) — free,
open, no API key or sign-up required.
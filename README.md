# Job Market Intelligence Analyzer (Python | Pandas | Tableau)

## Run in VS Code
1. Install Python 3.10+ and the VS Code "Python" extension.
2. File > Open Folder > job-market-analyzer.
3. Terminal > New Terminal, then: `pip install -r requirements.txt`
4. `python run.py` (the website opens in your browser).

## Use real data
Replace data/raw/jobs.csv with a CSV having these columns:
title, company, city, skills (comma separated), salary_lpa, experience, posted_date (YYYY-MM-DD)
Then run `python run.py` again. The included data is synthetic, so draw no real market conclusions from it.

## Tableau dashboard (Tableau Public is free)
1. Connect > Text file > data/processed/job_skills.csv
2. Sheet "Top skills": Skill to Rows, CNTD(Job Id) to Columns, sort descending.
3. Sheet "Salary by role": Title to Rows, Salary Lpa to Columns, set to Median. Use jobs_clean.csv as a second data source (one row per job).
4. Sheet "Skills by city": City to Columns, Skill to Rows, CNTD(Job Id) to Color.
5. Sheet "Monthly trend" (jobs_clean.csv): Posted Date (Month) to Columns, count of Job Id to Rows.
6. New Dashboard, drag in the four sheets, add City and Title filters.

## How it works
generate_data.py makes sample data, analyze.py cleans it with Pandas and exports files, web/ shows them.

"""Creates SAMPLE job postings (synthetic, not real market data)."""
import random
from datetime import date, timedelta
from pathlib import Path
import pandas as pd

ROLES = {
    "Data Analyst": (["SQL","Excel","Python","Power BI","Tableau","Statistics"], 6),
    "Data Scientist": (["Python","SQL","Machine Learning","Statistics","Pandas","Deep Learning"], 11),
    "ML Engineer": (["Python","Machine Learning","Deep Learning","Docker","AWS","Git"], 12),
    "Data Engineer": (["SQL","Python","Spark","AWS","ETL","Docker"], 10),
    "BI Developer": (["SQL","Power BI","Tableau","DAX","Excel","ETL"], 8),
}
CITIES = ["Bengaluru","Chennai","Hyderabad","Pune","Mumbai","Delhi NCR"]

def main(n=1200):
    random.seed(42)
    rows = []
    for i in range(n):
        title = random.choice(list(ROLES))
        skills, base = ROLES[title]
        picked = random.sample(skills, random.randint(3, 5))
        exp = random.choice([0,0,1,1,2,3,4,5])
        rows.append({
            "title": title, "company": f"Company {random.randint(1,60)}",
            "city": random.choice(CITIES), "skills": ", ".join(picked),
            "salary_lpa": round(base*(0.7+exp*0.18)*random.uniform(.85,1.2), 1),
            "experience": exp,
            "posted_date": date(2026,1,1)+timedelta(days=random.randint(0,333)),
        })
    path = Path(__file__).resolve().parents[1]/"data/raw/jobs.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    print("Sample data written:", path)

if __name__ == "__main__":
    main()

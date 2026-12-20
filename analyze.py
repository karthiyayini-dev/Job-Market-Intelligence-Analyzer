"""Clean job data, then export Tableau CSVs and website data."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT/"data/raw/jobs.csv", ROOT/"data/processed"

def clean(df):
    df.columns = df.columns.str.strip().str.lower()
    df = df.drop_duplicates().dropna(subset=["title","skills"]).copy()
    for c in ["title","city","company"]:
        df[c] = df[c].fillna("Unknown").str.strip()
    df["salary_lpa"] = pd.to_numeric(df["salary_lpa"], errors="coerce")
    df["salary_lpa"] = df["salary_lpa"].fillna(df.groupby("title")["salary_lpa"].transform("median"))
    df["experience"] = pd.to_numeric(df["experience"], errors="coerce")
    df["posted_date"] = pd.to_datetime(df["posted_date"], errors="coerce")
    df = df.reset_index(drop=True)
    df["job_id"] = df.index + 1
    return df

def explode_skills(df):
    s = df.assign(skill=df["skills"].str.split(",")).explode("skill")
    s["skill"] = s["skill"].str.strip()
    return s[s["skill"] != ""].drop_duplicates(["job_id","skill"])

def main():
    if not RAW.exists():
        raise SystemExit("Missing data/raw/jobs.csv. Run src/generate_data.py first.")
    OUT.mkdir(parents=True, exist_ok=True)
    df = clean(pd.read_csv(RAW))
    skills = explode_skills(df)
    df.to_csv(OUT/"jobs_clean.csv", index=False)
    skills[["job_id","skill","title","city","salary_lpa","posted_date"]].to_csv(OUT/"job_skills.csv", index=False)

    monthly = df.dropna(subset=["posted_date"]).groupby(df["posted_date"].dt.strftime("%Y-%m")).size()
    data = {
        "total": len(df),
        "monthly": [[k, int(v)] for k, v in monthly.items()],
        "jobs": [{"t": r.title, "c": r.city,
                  "p": None if pd.isna(r.salary_lpa) else r.salary_lpa,
                  "s": sorted(skills.loc[skills.job_id == r.job_id, "skill"])}
                 for r in df.itertuples()],
    }
    (ROOT/"web/data.js").write_text("const DATA=" + json.dumps(data) + ";", encoding="utf-8")
    print(f"Cleaned {len(df)} postings. Open web/index.html")

if __name__ == "__main__":
    main()

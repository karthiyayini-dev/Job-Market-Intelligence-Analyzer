from pathlib import Path
import sys, webbrowser
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/"src"))
import generate_data, analyze

if not (ROOT/"data/raw/jobs.csv").exists():
    generate_data.main()   # never overwrites your own data
analyze.main()
webbrowser.open((ROOT/"web/index.html").as_uri())

"""One-command project runner: collect 1,000+ public records, analyze, then optionally launch dashboard."""
import argparse, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def run(args):
    print("\n$", " ".join(map(str,args)), flush=True)
    subprocess.run(args,cwd=ROOT,check=True)

def main():
    p=argparse.ArgumentParser(); p.add_argument("--target",type=int,default=1000); p.add_argument("--days",type=int,default=90); p.add_argument("--dashboard",action="store_true"); a=p.parse_args()
    if a.target<1000: raise SystemExit("The major-project minimum is 1,000 records.")
    run([sys.executable,"src/collect_live.py","--target",str(a.target),"--days",str(a.days)])
    run([sys.executable,"src/analyze.py"])
    if a.dashboard: run([sys.executable,"-m","streamlit","run","src/dashboard.py"])
    else: print("Done. Start dashboard with: python -m streamlit run src/dashboard.py")
if __name__=="__main__": main()

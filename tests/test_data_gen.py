import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"src"/"matcher"/"data_gen.py"
DATA=ROOT/"data"/"synthetic"
FILES=['candidates.jsonl','jobs.jsonl','applications.jsonl']

def run_and_read():

    subprocess.run([sys.executable,str(SCRIPT)],cwd=ROOT,check=True) 
    return [(DATA/name).read_bytes() for name in FILES]

def test_same_output():
    first= run_and_read()
    second= run_and_read()
    assert first==second


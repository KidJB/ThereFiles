import sys,subprocess,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import items
root=Path(__file__).resolve().parent
def work(k):
    cmd=['C:/Program Files/Blender Foundation/Blender 4.5/blender.exe','-b','-t','4','--factory-startup','--python-exit-code','3','--python',str(root/'photograph.py'),'--',k,*sys.argv[2:]]
    r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
    print(k,r.returncode,r.stdout[-900:] if r.returncode else '',flush=True)
    return r.returncode
with ThreadPoolExecutor(3) as pool:
    sys.exit(int(any(list(pool.map(work,items.pick(sys.argv[1]))))))

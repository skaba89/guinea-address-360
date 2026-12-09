import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
required=['app/main.py','infrastructure/postgis/001_initial.sql','docs/pilot-gate.md']
missing=[p for p in required if not (root/p).is_file()]
if missing:
    sys.exit('Missing: '+', '.join(missing))
subprocess.run([sys.executable,'-m','pytest','-q'],cwd=root,check=True)
print('Baseline passed; pilot gate NOT certified')

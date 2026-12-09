import json
import re
import sys
from pathlib import Path

REQUIRED = {"python_docker","postgis","offline_browser","qr_decode","integrated_map_api","server_access","citizen_agent_e2e"}
def evaluate(report):
    if not isinstance(report, dict) or not re.fullmatch(r"[a-f0-9]{40}", str(report.get("commit",""))):
        return False
    evidence = report.get("evidence", {})
    if not isinstance(evidence, dict):
        return False
    return all(isinstance(evidence.get(k),dict) and evidence[k].get("result")=="pass" and isinstance(evidence[k].get("artifact"),str) and evidence[k]["artifact"].strip() for k in REQUIRED)

if __name__ == "__main__":
    report=json.loads(Path(sys.argv[1]).read_text())
    complete=evaluate(report)
    print("EVIDENCE COMPLETE — HUMAN REVIEW REQUIRED" if complete else "NO-GO — missing evidence")
    sys.exit(0 if complete else 1)

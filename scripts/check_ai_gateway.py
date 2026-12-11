import os
from app.ai_client import check
if __name__=="__main__":
    if not os.getenv("GA360_AI_QUALITY_URL") or not os.getenv("GA360_AI_TOKEN"):
        raise SystemExit("Gateway configuration required")
    result=check({"lon":0,"lat":0,"synthetic":True})
    print("Quality decision:",result["status"],"; official:",result["official"])
    print("Fail-closed result alone does not establish gateway connectivity.")

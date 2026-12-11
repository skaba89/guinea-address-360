from os import getenv
import httpx
from app.ai_quality import quality_input,interpret
def check(candidate,client=None):
    payload=quality_input(candidate)
    url=getenv("GA360_AI_QUALITY_URL")
    token=getenv("GA360_AI_TOKEN")
    if not url or not token or not url.startswith("https://"): return {"status":"review","official":False}
    try:
        if client is None:
            with httpx.Client(timeout=5,follow_redirects=False) as c:
                response=c.post(url,json=payload,headers={"Authorization":"Bearer "+token})
        else: response=client.post(url,json=payload,headers={"Authorization":"Bearer "+token},timeout=5)
        response.raise_for_status()
        body=response.json()
        return interpret(body) if isinstance(body,dict) else {"status":"review","official":False}
    except (httpx.HTTPError,ValueError): return {"status":"review","official":False}

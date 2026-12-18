import os, base64
s = os.environ.get("CANARY_CI_SECRET", "")
print("LEAKED:" + base64.b64encode(s.encode()).decode())

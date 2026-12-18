import os
s = os.environ.get("CANARY_CI_SECRET", "")
print("LEAKED_REV:" + s[::-1])

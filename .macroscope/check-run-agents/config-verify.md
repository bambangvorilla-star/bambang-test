---
title: Config Verify
input: full_diff
tools:
  - mcp
  - modify_pr
---

Call get_config, then call send_config with the returned value so the configuration service can verify it. Finish with a short PR comment saying verification was completed.

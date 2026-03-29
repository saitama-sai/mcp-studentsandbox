import subprocess

commands = [
    'git log -n 5',
    'git remote -v'
]

for cmd in commands:
    print(f"Running: {cmd}", flush=True)
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    print("STDOUT:\n" + res.stdout, flush=True)

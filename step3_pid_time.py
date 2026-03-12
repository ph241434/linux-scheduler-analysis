#!/usr/bin/env python3

import subprocess
import matplotlib.pyplot as plt

result = subprocess.check_output(["ps", "-eo", "pid,time"], text=True)

pids = []
times = []

lines = result.splitlines()[1:]

for line in lines:
    parts = line.split()

    if len(parts) != 2:
        continue

    try:
        pid = int(parts[0])
        t = parts[1]

        split = t.split(":")

        if len(split) == 2:
            m = int(split[0])
            s = float(split[1])
            total = m * 60 + s

        elif len(split) == 3:
            h = int(split[0])
            m = int(split[1])
            s = float(split[2])
            total = h * 3600 + m * 60 + s

        else:
            continue

        pids.append(pid)
        times.append(total)

    except:
        continue

plt.figure()
plt.scatter(pids, times, s=10)
plt.xlabel("PID")
plt.ylabel("CPU Time (seconds)")
plt.title("PID vs CPU Time")
plt.savefig("step3_plot2_pid_time.png", dpi=200)

print("Saved step3_plot2_pid_time.png")
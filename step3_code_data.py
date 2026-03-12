#!/usr/bin/env python3

import os
import matplotlib.pyplot as plt

codes = []
datas = []

page_size = os.sysconf("SC_PAGE_SIZE")

for pid in os.listdir("/proc"):
    if not pid.isdigit():
        continue

    try:
        path = "/proc/" + pid + "/statm"

        with open(path) as f:
            parts = f.read().split()

        # statm fields: size resident shared text lib data dt
        if len(parts) >= 6:
            text_pages = int(parts[3])   # CODE (text)
            data_pages = int(parts[5])   # DATA (data + stack)

            codes.append(text_pages * page_size)
            datas.append(data_pages * page_size)

    except:
        continue

plt.figure()
plt.scatter(codes, datas, s=10)
plt.xlabel("CODE (bytes)")
plt.ylabel("DATA (bytes)")
plt.title("CODE vs DATA")
plt.savefig("step3_plot1_code_data.png", dpi=200)

print("Saved step3_plot1_code_data.png")
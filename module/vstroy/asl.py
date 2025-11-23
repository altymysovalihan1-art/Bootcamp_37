# from math import pi, sin, cos
# date = [5, 3, 2]
# labels = ["A","B","C"]
# total = sum(date)
# for i, v in enumerate(date):
#     percent = v/total*100

import time
text = "Puthon is Fun!"
colors = [31, 32, 33, 34, 35, 36, 37]

for i in range(10):
    line = ""
    for idx, char in enumerate(text):
        color_code = colors[(idx + i) % len(colors)]
        line += f"\033[1;{color_code}m{char}\033[0m"
    print(line)
    time.sleep(0.3)
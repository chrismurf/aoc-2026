#!/usr/bin/env python3
import sys
import math

histogram = {}
for line in open("input.txt", "rt").readlines():
    line = int(line.strip())
    histogram[line] = histogram.get(line, 0) + 1

sorted_hist = sorted(histogram.items(), key=lambda kv: kv[1], reverse=True)
print("Part 1:", math.prod((val for val, count in sorted_hist[:3])))
print("Part 2:", math.prod((val for val, count in sorted_hist[-3:])))


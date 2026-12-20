#!/usr/bin/env python
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split(",") if "," in line else line.split("\t")
    if len(parts) < 3:
        continue

    airline = parts[0].strip()
    if airline == "AIRLINE" or not airline:
        continue

    try:
        dep_delay = int(float(parts[2].strip()))
        print("%s\t%d" % (airline, dep_delay))
    except ValueError:
        continue

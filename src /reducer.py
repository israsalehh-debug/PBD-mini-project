#!/usr/bin/env python
import sys

current_airline = None
total_delay = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    parts = line.split("\t")
    if len(parts) < 2:
        continue
    airline = parts[0].strip()
    try:
        delay = int(float(parts[1].strip()))
    except ValueError:
        continue

    if current_airline == airline:
        total_delay += delay
    else:
        if current_airline is not None:
            print("%s\t%d" % (current_airline, total_delay))
        current_airline = airline
        total_delay = delay

if current_airline is not None:
    print("%s\t%d" % (current_airline, total_delay))

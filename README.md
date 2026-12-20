# PBD Mini Project — Flight Delay Analysis

Hadoop Streaming (MapReduce) project on Cloudera QuickStart VM to aggregate departure delays by airline from `flights.csv`.

## Structure
- `src/mapper.py` — parses airline and departure delay
- `src/reducer.py` — sums delays per airline
- `output/part-00000` — MapReduce output (12 airlines; highest: AA = 335, lowest: AS = -138)

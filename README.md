# shard-balance

Measure load imbalance across four partition buckets.

## Quick start

Use Python 3.12 on a Unix-like system. No third-party libraries are required.
Review the source before running locally.

```sh
python3 -B main.py < sample.txt
```

### Example input

```text
12 7 7 92 0 100 2 7
```

### Expected JSON

```json
{
  "loads": [
    4,
    0,
    1,
    3
  ],
  "spread": 4,
  "hot": [
    0
  ]
}
```

## Input and output

Space-separated integers from 0 to 100 inclusive. Each request ID routes by value modulo 4. Return counts per shard as loads, maximum minus minimum as spread and ascending busiest shard indexes as hot. Read one dataset from standard input. Output one JSON value.
Object keys follow the example and cases.json. Positions are zero-based
unless stated otherwise. A zero-byte input must return exit code 2.

## Verification

Run `python3 -m unittest -v` with Python 3.11+ and the runtime above.
The tests use the 9 input/output pairs in cases.json and an empty input.


## Limits

For small in-memory examples. Input outside the format above is unsupported.
These examples check specific behaviors and cannot establish correctness for all data.
Generated with AI assistance through ASTAFOFO Forge.

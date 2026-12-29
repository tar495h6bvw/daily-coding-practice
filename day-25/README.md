# Day 25: Single Number

Every element appears twice except one. Find the single one.

## Approach

XOR all numbers together. Pairs cancel out (`x ^ x = 0`) and
`x ^ 0 = x`, so what remains is the unpaired value.
O(n) time, O(1) extra space.

## Run

```bash
python3 day-25/single_number.py
```

The script runs a few `assert` self-tests and prints a confirmation message.

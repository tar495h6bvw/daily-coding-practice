# Day 27: Roman Numeral to Integer

Scan left to right: subtract a symbol when the next one is larger
(IV, IX, XL...), otherwise add it. Time O(n), extra space O(1).

Run it with:

```bash
python3 day-27/roman_to_integer.py
```

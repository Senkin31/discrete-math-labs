# Lab 3. Turing machine

Task 11 (level III): greatest common divisor of two unary numbers.

Input `1^a*1^b` (a, b ≥ 1), output `1^gcd(a, b)`. Example: `1111*11` → `11`.

The machine follows Euclid's algorithm by subtraction. It pairs the 1s of the two numbers (marks `x` and `y`), erases the paired part of the larger number (mark `e`) and repeats until the numbers are equal. It has 13 states (`q0`–`q11`, halt `qH`), tape alphabet `{1, *, x, y, e, blank}` and 42 instructions.

| File | What it is |
|---|---|
| `gcd_unary.yaml` | The machine for the simulator https://turingmachine.io |

## Run

1. Open https://turingmachine.io and choose **Edit → New blank document**.
2. Replace the text in the editor with the contents of `gcd_unary.yaml` and press **Load machine**.
3. Press **Run**. To try another pair, change the line `input: '1111*11'`.

Tests from the report:

| Input | Result | Steps |
|---|---|---|
| `1111*11` | `11` | 78 |
| `111111*1111` | `11` | 208 |
| `111*11` | `1` | 92 |

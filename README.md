# Command-Line Unit Converter

A Python command-line program that converts length, weight, and temperature. It validates user input, handles unknown units, and rejects temperatures below absolute zero.

## Requirements

- Python 3.8 or later
- pytest (only needed to run the test suite)

## Run the converter

Open Terminal in this folder and run:

```bash
python3 converter.py
```

Choose a category, enter a number, and provide the source and destination units.

Supported units:

- **Length:** `km`, `m`, `cm`, `inch`
- **Weight:** `kg`, `g`, `lb`
- **Temperature:** `C`, `F`, `K`

The converter accepts unit names regardless of capitalization. If you type letters instead of a number, an unknown unit, or a temperature below absolute zero, it displays a friendly error instead of crashing.

## Run the tests

Install pytest if it is not already installed:

```bash
python3 -m pip install pytest
```

Then run:

```bash
python3 -m pytest
```

## Sample session

```text
=== Unit Converter ===

Choose a category:
1. Length (km, m, cm, inch)
2. Weight (kg, g, lb)
3. Temperature (C, F, K)
4. Quit
Enter your choice (1-4): 3
Enter the value: abc
Please enter a valid number (for example, 12 or 3.5).
Enter the value: 100
Convert from unit: C
Convert to unit: F
100 C = 212.0000 F

Would you like to convert again? (y/n): y

Choose a category:
1. Length (km, m, cm, inch)
2. Weight (kg, g, lb)
3. Temperature (C, F, K)
4. Quit
Enter your choice (1-4): 3
Enter the value: -1
Convert from unit: K
Convert to unit: C
Conversion error: Temperature cannot be below absolute zero (0 K).

Would you like to convert again? (y/n): n
Goodbye!
```

## Project files

- `converter.py` — interactive converter and conversion functions
- `test_converter.py` — automated unit tests
- `README.md` — setup, run instructions, and sample session

# Spendly

A simple command-line expense tracker. Expenses are saved in a JSON file, and totals can be converted to other currencies using the free Frankfurter exchange-rate API.

## Features

- Add, list and delete expenses
- Totals grouped by category
- Convert your total to another currency (live rates)
- Clear error messages for bad input and network problems

## Setup

```bash
git clone https://github.com/pappurivishnu1226-maker/spendly1.git
cd spendly1
python -m venv venv
source venv/Scripts/activate    # Git Bash on Windows (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

## Usage

```bash
python -m spendly.cli add 250 food --note "lunch"
python -m spendly.cli add 1200 travel
python -m spendly.cli list
python -m spendly.cli total
python -m spendly.cli total --currency USD
python -m spendly.cli delete 2
```

Example output:

```
Total: 1450.00 INR
  food      : 250.00
  travel    : 1200.00
Converted: 15.64 USD (rate 0.010784)
```

## Project structure

```
spendly/
├── api.py        # exchange-rate API call
├── cli.py        # command-line commands
├── storage.py    # read/write expenses.json
└── tracker.py    # ExpenseTracker class
```

## Tech used

Python, argparse, JSON, requests, Git/GitHub
## Author
Built as a fresher training project.

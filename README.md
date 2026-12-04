# Expense Analyzer CLI

A Python command-line tool that reads expense records from a CSV file, calculates category-wise spending totals and percentages, filters expenses by category, and exports structured summary reports to JSON.

## Features
- Loads and validates expense transactions from `expenses.csv`
- Generates a category-wise summary report with total spent, item count, share percentage, and highest spending category
- Allows adding new expenses directly from the CLI
- Filters transactions by a specific category with a category subtotal
- Exports summary statistics to `summary.json`

## Project Structure
```text
ExpenseAnalyser/
├── main.py
├── expenses.csv
├── summary.json
└── README.md

```
## How to Run
1. Open a terminal or PowerShell inside the `ExpenseAnalyser` folder.
2. Run the application:
   ```bash
   python main.py
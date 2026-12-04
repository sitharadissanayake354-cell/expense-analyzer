import csv
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "expenses.csv"
JSON_FILE = BASE_DIR / "summary.json"


def load_expenses(csv_path: Path) -> list[dict]:
    if not csv_path.exists():
        return []

    expenses = []
    with csv_path.open(mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                amount = float(row["amount"].strip())
                if amount < 0:
                    continue
                expenses.append({
                    "date": row["date"].strip(),
                    "category": row["category"].strip().title(),
                    "description": row["description"].strip(),
                    "amount": amount,
                })
            except (KeyError, ValueError, TypeError):
                continue
    return expenses


def add_expense(csv_path: Path) -> None:
    date_str = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()
    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")

    category = input("Category (e.g., Food, Transport, Bills): ").strip().title()
    description = input("Description: ").strip()

    while True:
        amount_input = input("Amount: ").strip()
        try:
            amount = float(amount_input)
            if amount > 0:
                break
            print("Please enter a positive number.")
        except ValueError:
            print("Invalid number. Try again.")

    file_exists = csv_path.exists() and csv_path.stat().st_size > 0
    with csv_path.open(mode="a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["date", "category", "description", "amount"]
        )
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "date": date_str,
            "category": category or "General",
            "description": description or "Expense",
            "amount": f"{amount:.2f}",
        })
    print("Expense added to expenses.csv!")


def analyze_expenses(expenses: list[dict]) -> dict:
    total_spent = sum(item["amount"] for item in expenses)
    category_totals: dict[str, float] = {}
    category_counts: dict[str, int] = {}

    for item in expenses:
        cat = item["category"]
        category_totals[cat] = category_totals.get(cat, 0.0) + item["amount"]
        category_counts[cat] = category_counts.get(cat, 0) + 1

    categories_summary = []
    for cat, total in sorted(
        category_totals.items(), key=lambda x: x[1], reverse=True
    ):
        percentage = (total / total_spent * 100) if total_spent > 0 else 0.0
        categories_summary.append({
            "category": cat,
            "transactions": category_counts[cat],
            "total": round(total, 2),
            "percentage": round(percentage, 2),
        })

    top_category = (
        categories_summary[0]["category"] if categories_summary else None
    )

    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_transactions": len(expenses),
        "total_spent": round(total_spent, 2),
        "highest_spending_category": top_category,
        "categories": categories_summary,
    }


def print_summary(summary: dict) -> None:
    print("\n" + "=" * 54)
    print("         EXPENSE CATEGORY SUMMARY REPORT")
    print("=" * 54)
    print(f"Total Transactions : {summary['total_transactions']}")
    print(f"Total Spent        : {summary['total_spent']:.2f}")
    print(f"Top Category       : {summary['highest_spending_category'] or 'N/A'}")
    print("-" * 54)
    print(f"{'Category':<15} {'Items':>6} {'Total':>12} {'Share':>10}")
    print("-" * 54)

    for row in summary["categories"]:
        print(
            f"{row['category']:<15} "
            f"{row['transactions']:>6} "
            f"{row['total']:>12.2f} "
            f"{row['percentage']:>9.1f}%"
        )
    print("=" * 54)


def filter_by_category(expenses: list[dict]) -> None:
    target = input("Enter category to filter (e.g., Food): ").strip().lower()
    matches = [e for e in expenses if e["category"].lower() == target]

    if not matches:
        print(f"No records found for category '{target}'.")
        return

    print(f"\n--- Records for '{target.title()}' ---")
    subtotal = 0.0
    for item in matches:
        subtotal += item["amount"]
        print(f"  {item['date']} | {item['description']} | {item['amount']:.2f}")
    print(f"Subtotal ({target.title()}): {subtotal:.2f}")


def save_summary_json(summary: dict, json_path: Path) -> None:
    with json_path.open(mode="w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)
    print(f"Summary exported to {json_path.name}")


def main() -> None:
    while True:
        expenses = load_expenses(CSV_FILE)
        print("\n1. View Category Summary & Export JSON")
        print("2. Add New Expense")
        print("3. Filter by Category")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()
        if choice == "1":
            if not expenses:
                print("No expenses found in expenses.csv.")
                continue
            summary = analyze_expenses(expenses)
            print_summary(summary)
            save_summary_json(summary, JSON_FILE)
        elif choice == "2":
            add_expense(CSV_FILE)
        elif choice == "3":
            filter_by_category(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1 to 4.")


if __name__ == "__main__":
    main()
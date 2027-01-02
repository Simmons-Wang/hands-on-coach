import argparse

from storage import load_expenses


def main():
    parser = argparse.ArgumentParser(prog="expenses")
    parser.add_argument("command", choices=["list"])
    parser.parse_args()
    for item in load_expenses("expenses.json"):
        print(f"{item['date']}  {item['amount']:>8.2f}  {item['note']}")


if __name__ == "__main__":
    main()

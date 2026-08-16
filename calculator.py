"""Compound Interest Calculator."""
import argparse

def calculate(principal, rate, years):
    return round(float(principal) * (1 + float(rate) / 100) ** int(years), 2)

def main():
    parser = argparse.ArgumentParser(description="Compound Interest Calculator")
    parser.add_argument("principal")
    parser.add_argument("rate")
    parser.add_argument("years")
    values = vars(parser.parse_args())
    print(calculate(**values))

if __name__ == "__main__":
    main()

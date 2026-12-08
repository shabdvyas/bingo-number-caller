#!/usr/bin/env python3
"""Bingo Number Caller - call Bingo numbers B1-B15, I16-I30, N31-N45, G46-G60, O61-O75.

Run:  python3 bingo_number_caller.py [--calls N] [--demo]
"""
import argparse
import random

LETTERS = [("B", 1, 15), ("I", 16, 30), ("N", 31, 45), ("G", 46, 60), ("O", 61, 75)]


def all_numbers():
    """Return the full shuffled deck of 75 Bingo balls."""
    balls = [f"{letter}{n}" for letter, lo, hi in LETTERS for n in range(lo, hi + 1)]
    random.shuffle(balls)
    return balls


def main():
    parser = argparse.ArgumentParser(description="Call Bingo numbers.")
    parser.add_argument("--calls", type=int, default=10, help="How many numbers to call")
    parser.add_argument("--demo", action="store_true", help="Non-interactive demo (5 calls)")
    args = parser.parse_args()

    calls = 5 if args.demo else max(1, min(args.calls, 75))
    deck = all_numbers()
    print("🎱 Bingo! Numbers called:")
    for i, ball in enumerate(deck[:calls], 1):
        print(f"  {i}. {ball}")
    print(f"\n{calls} of 75 numbers called. {75 - calls} remain in the cage.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Password generator: strong random passwords with a chosen length and complexity.

Uses the `secrets` module (cryptographically secure), not `random`.
"""
import secrets
import string

MIN_LENGTH, MAX_LENGTH = 4, 128

AMBIGUOUS = "O0Il1|"  # characters that are easy to confuse when read


def get_length():
    """Ask for a length until a valid one is entered."""
    while True:
        s = input(f"Password length ({MIN_LENGTH}-{MAX_LENGTH}): ").strip()
        try:
            n = int(s)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if MIN_LENGTH <= n <= MAX_LENGTH:
            return n
        print(f"  Length must be between {MIN_LENGTH} and {MAX_LENGTH}.")


def yes_no(prompt, default=True):
    hint = "Y/n" if default else "y/N"
    s = input(f"{prompt} [{hint}]: ").strip().lower()
    return default if not s else s.startswith("y")


def choose_complexity():
    """Return the list of character sets the user wants to include."""
    while True:
        print("\nInclude which character types?")
        sets = []
        if yes_no("  Lowercase letters (a-z)"):
            sets.append(string.ascii_lowercase)
        if yes_no("  Uppercase letters (A-Z)"):
            sets.append(string.ascii_uppercase)
        if yes_no("  Digits (0-9)"):
            sets.append(string.digits)
        if yes_no("  Symbols (!@#$...)"):
            sets.append(string.punctuation)
        if sets:
            break
        print("  Select at least one character type.")

    if yes_no("  Exclude look-alike characters (O, 0, I, l, 1, |)", default=False):
        sets = ["".join(c for c in s if c not in AMBIGUOUS) for s in sets]
    return sets


def generate_password(length, sets):
    """Build a password with at least one character from every chosen set."""
    # One guaranteed character from each set, then fill the rest from the full pool.
    chars = [secrets.choice(s) for s in sets]
    pool = "".join(sets)
    chars += [secrets.choice(pool) for _ in range(length - len(chars))]

    # Shuffle securely so the guaranteed characters aren't always at the start.
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def strength(length, sets):
    """Rough strength label based on length and variety."""
    score = length + 4 * len(sets)
    if score < 14:
        return "Weak"
    if score < 22:
        return "Medium"
    if score < 30:
        return "Strong"
    return "Very strong"


def main():
    print("===== PASSWORD GENERATOR =====")
    while True:
        length = get_length()
        sets = choose_complexity()
        if length < len(sets):
            print("  Length is too short for the selected character types.")
            continue

        password = generate_password(length, sets)
        print(f"\n  Your password: {password}")
        print(f"  Strength:      {strength(length, sets)}")

        if not yes_no("\nGenerate another?", default=False):
            print("Goodbye! Store your password somewhere safe.")
            break
        print()


if __name__ == "__main__":
    main()

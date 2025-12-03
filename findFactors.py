def get_factors(n: int) -> list[int]:
    """Return a sorted list of all positive factors of n."""
    if n == 0:
        # Every non-zero integer is a factor of 0; this is infinite.
        # Here we choose to handle 0 as a special case in main(), not here.
        raise ValueError("Zero has infinitely many factors.")

    n = abs(n)
    factors = []

    # Check divisors up to sqrt(n) for efficiency
    i = 1
    while i * i <= n:
        if n % i == 0:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
        i += 1

    return sorted(factors)


def main() -> None:
    """Read a number from the user and print all its factors."""
    user_input = input("Enter an integer to find its factors: ")

    try:
        num = int(user_input)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        return

    if num == 0:
        print("0 has infinitely many factors (every non-zero integer divides 0).")
        return

    factors = get_factors(num)

    print(f"Factors of {num} are:")
    print(", ".join(str(f) for f in factors))


if __name__ == "__main__":
    main()



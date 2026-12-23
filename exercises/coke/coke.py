VALID_COINS = {25, 10, 5}

def main():
    amount_due = 50
    while amount_due > 0:
        print(f"Amount Due: {amount_due}")
        raw = input("Insert Coin: ").strip()
        try:
            coin = int(raw)
        except ValueError:
            continue

        if coin in VALID_COINS:
            amount_due -= coin

    change_owed = abs(amount_due)
    print(f"Change Owed: {change_owed}")


if __name__ == "__main__":
    main()

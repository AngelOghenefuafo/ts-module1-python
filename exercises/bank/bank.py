def value(greeting):
    cleaned = greeting.strip().lower()
    if cleaned.startswith("hello"):
        return 0
    elif cleaned.startswith("h"):
        return 20
    return 100


def main():
    greeting = input("Greeting: ")
    print(f"${value(greeting)}")


if __name__ == "__main__":
    main()
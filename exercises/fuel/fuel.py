def parse_fraction(prompt="Fraction: "):
    while True:
        raw = input(prompt).strip()
        parts = raw.split("/")
        if len(parts) != 2:
            continue
        try:
            x = int(parts[0].strip())
            y = int(parts[1].strip())
            if y == 0 or x < 0 or y < 0 or x > y:
                continue
            return x / y
        except ValueError:
            continue


def format_gauge(fraction):
    percentage = round(fraction * 100)
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


def main():
    fraction = parse_fraction()
    print(format_gauge(fraction))


if __name__ == "__main__":
    main()
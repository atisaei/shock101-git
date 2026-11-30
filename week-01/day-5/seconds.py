def split_seconds(total):
    days = total // 86400
    rem = total % 86400

    hours = rem // 3600
    rem = rem % 3600

    minutes = rem // 60
    seconds = rem % 60

    return f"{days} days, {hours:02d}:{minutes:02d}:{seconds:02d}"


if __name__ == "__main__":
    test_cases = [200000, 59, 3600, 86400]
    for s in test_cases:
        print(f"{s} -> {split_seconds(s)}")
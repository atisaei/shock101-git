def main():
    raw_name = input("Enter your name: ")
    name = raw_name.strip().title()

    weight = float(input("Enter your weight in kg: "))
    height_cm = float(input("Enter your height in cm: "))

    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    daily_water = weight * 0.033

    print(f"\nHello, {name}!")
    print(f"Your BMI: {bmi:.1f}")
    print(f"Daily water intake: {daily_water:.2f} L")

if __name__ == "__main__":
    main()

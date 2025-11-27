def to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def main():
    print("=== TEMPERATURE CONVERTER ===")

    # Get numeric input
    try:
        temp = float(input("Enter temperature value: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    print("\nChoose conversion:")
    print("1. Convert to Celsius")
    print("2. Convert to Fahrenheit")
    
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        result = to_celsius(temp)
        print(f"\n{temp}°F = {result:.2f}°C")
    elif choice == "2":
        result = to_fahrenheit(temp)
        print(f"\n{temp}°C = {result:.2f}°F")
    else:
        print("\nInvalid option selected.")

if __name__ == "__main__":
    main()

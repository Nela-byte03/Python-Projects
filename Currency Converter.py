def usd_to_zar(usd, rate):
    return usd * rate

def zar_to_usd(zar, rate):
    return zar / rate

def main():
    print("=== CURRENCY CONVERTER (USD ↔ ZAR) ===")

    # You can update the exchange rate here
    exchange_rate = 18.50  # Example: 1 USD = 18.50 ZAR

    try:
        amount = float(input("Enter the amount: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    print("\nChoose conversion:")
    print("1. USD → ZAR (Rand)")
    print("2. ZAR → USD")
    
    choice = input("Enter 1 or 2: ")

    if choice == "1":
        result = usd_to_zar(amount, exchange_rate)
        print(f"\n${amount:.2f} = R{result:.2f}")
    elif choice == "2":
        result = zar_to_usd(amount, exchange_rate)
        print(f"\nR{amount:.2f} = ${result:.2f}")
    else:
        print("\nInvalid option selected.")

if __name__ == "__main__":
    main()

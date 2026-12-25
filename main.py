
exchange_rate = 92.82

print("===== GLOBAL CURRENCY CONVERTER =====")

while True:

    print("\n1. INR to USD")
    print("2. USD to INR")

    # Validate conversion choice
    while True:
        choice = input("Choose conversion (1 or 2): ")

        if choice == "1" or choice == "2":
            break
        else:
            print("Invalid choice! Please try again.")

    # INR to USD
    if choice == "1":
        print("\nYou selected INR to USD")

        while True:
            INR = input("Enter amount in INR: ")

            if INR.isdigit():
                INR = float(INR)

                if INR > 0:
                    break
                else:
                    print("Enter a positive amount.")

            else:
                print("Please enter numbers only.")

        USD = INR / exchange_rate

        print(f"Converted amount: ${USD:.2f}")

    # USD to INR
    elif choice == "2":
        print("\nYou selected USD to INR")

        while True:
            USD = input("Enter amount in USD: ")

            if USD.isdigit():
                USD = float(USD)

                if USD > 0:
                    break
                else:
                    print("Enter a positive amount.")

            else:
                print("Please enter numbers only.")

        INR = USD * exchange_rate

        print(f"Converted amount: ₹{INR:.2f}")

    # Ask for another conversion
    while True:
        again = input(
            "\nDo you want another conversion? (yes/no): "
        ).lower()

        if again == "yes":
            break

        elif again == "no":
            print("\nThank you for using Currency Converter!")
            break

        else:
            print("Please enter yes or no.")

    if again == "no":
        break

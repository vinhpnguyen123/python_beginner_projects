while True:
    amount = float(input("Enter the amount to convert: "))
    from_currency = input("Enter the currency you are converting from (e.g., USD, EUR): ").strip().upper()
    to_currency = input("Enter the currency you are converting to (e.g., USD, EUR): ").strip().upper()
    to_currency_1 = input("Enter the currency you are converting to (e.g., USD, EUR): ").strip().upper()
    to_currency_2 = input("Enter the currency you are converting to (e.g., USD, EUR): ").strip().upper()

    exchange_rates = {
        'USD': 1.0,
        'EUR': 0.85,
        'GBP': 0.75,
        'JPY': 110.0,
        'AUD': 1.35,
        'CAD': 1.25,
        'CHF': 0.92,
        'CNY': 6.45,
        'SEK': 8.62,
        'NZD': 1.42
    }       

    if from_currency not in exchange_rates or to_currency not in exchange_rates:
        print("Unsupported currency. Please use one of the following:", ', '.join(exchange_rates.keys()))
    else:
        converted_amount = amount / exchange_rates[from_currency] * exchange_rates[to_currency]
        converted_amount_1 = amount / exchange_rates[from_currency] * exchange_rates[to_currency_1]
        converted_amount_2 = amount / exchange_rates[from_currency] * exchange_rates[to_currency_2]

        print(f"{amount} {from_currency} is approximately {converted_amount:.2f} {to_currency}")
        print(f"{amount} {from_currency} is approximately {converted_amount_1:.2f} {to_currency_1}")
        print(f"{amount} {from_currency} is approximately {converted_amount_2:.2f} {to_currency_2}")
    conversion_again = input("Do you want to perform another conversion? (y/n): ").strip().lower()
    if conversion_again != 'y':
        break
    else:
        print(f"You have converted {amount} {from_currency} to {converted_amount:.2f} {to_currency}, {converted_amount_1:.2f} {to_currency_1}, and {converted_amount_2:.2f} {to_currency_2}.")   
        continue


# version 2
'''
exchange_rates = {
        'USD': 1.0,
        'EUR': 0.85,
        'GBP': 0.75,
        'JPY': 110.0,
        'AUD': 1.35,
        'CAD': 1.25,
        'CHF': 0.92,
        'CNY': 6.45,
        'SEK': 8.62,
        'NZD': 1.42
        }

def get_float_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ Invalid input. Please enter a number.") 
def get_user_input():
    amount = get_float_input("Enter the amount you want to convert: ")
    while True:
        from_currency = input("Enter the currency you want to convert(USD,EUR,...): ").strip().upper()
        to_currency = input("Enter the currency you want to convert to(USD,EUR,...): ").strip().upper()
        if from_currency in exchange_rates and to_currency in exchange_rates:
            return amount, from_currency, to_currency
        else:
            print("Invalid currency! Please enter a new one")
while True:
    amount, from_currency, to_currency = get_user_input()  
    
    convert_amount = amount / exchange_rates[from_currency] * exchange_rates[to_currency]
    print(f"You converted {amount} {from_currency} to {convert_amount:.2f} {to_currency}")
    play_again = input("Do you want to continue converting money(y/n): ").strip().lower()
    if play_again != 'y':
        print("Thanks for using the currency converter machine!")
        break

'''
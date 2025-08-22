# cli_currency_converter.py

# Sample exchange rates relative to 1 USD
exchange_rates = {
    "USD": 1.0,
    "EUR": 0.92,
    "INR": 83.0,
    "GBP": 0.79,
    "JPY": 146.0
}

def convert(amount, from_currency, to_currency):
    if from_currency not in exchange_rates or to_currency not in exchange_rates:
        return "Currency not supported."
    usd_amount = amount / exchange_rates[from_currency]
    return usd_amount * exchange_rates[to_currency]

def main():
    print("Currency Converter")
    print("Supported currencies:", ", ".join(exchange_rates.keys()))
    
    from_currency = input("From currency: ").upper()
    to_currency = input("To currency: ").upper()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Invalid amount entered.")
        return
    
    result = convert(amount, from_currency, to_currency)
    if isinstance(result, str):
        print(result)
    else:
        print(f"{amount} {from_currency} = {result:.2f} {to_currency}")

if __name__ == "__main__":
    main()

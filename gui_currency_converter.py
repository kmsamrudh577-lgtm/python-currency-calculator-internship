# gui_currency_converter.py
import tkinter as tk
from tkinter import ttk

# Sample exchange rates relative to 1 USD
exchange_rates = {
    "USD": 1.0,
    "EUR": 0.92,
    "INR": 83.0,
    "GBP": 0.79,
    "JPY": 146.0
}

def convert():
    try:
        amount = float(amount_entry.get())
        from_curr = from_currency.get()
        to_curr = to_currency.get()
        
        usd_amount = amount / exchange_rates[from_curr]
        converted = usd_amount * exchange_rates[to_curr]
        
        result_label.config(text=f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr}")
    except ValueError:
        result_label.config(text="Invalid amount!")

root = tk.Tk()
root.title("Currency Converter")

# Input
tk.Label(root, text="Amount:").grid(row=0, column=0, padx=5, pady=5)
amount_entry = tk.Entry(root)
amount_entry.grid(row=0, column=1, padx=5, pady=5)

# From currency
tk.Label(root, text="From:").grid(row=1, column=0, padx=5, pady=5)
from_currency = ttk.Combobox(root, values=list(exchange_rates.keys()))
from_currency.grid(row=1, column=1, padx=5, pady=5)
from_currency.current(0)

# To currency
tk.Label(root, text="To:").grid(row=2, column=0, padx=5, pady=5)
to_currency = ttk.Combobox(root, values=list(exchange_rates.keys()))
to_currency.grid(row=2, column=1, padx=5, pady=5)
to_currency.current(1)

# Convert button
convert_button = tk.Button(root, text="Convert", command=convert)
convert_button.grid(row=3, column=0, columnspan=2, pady=10)

# Result
result_label = tk.Label(root, text="Result will appear here", font=("Arial", 14))
result_label.grid(row=4, column=0, columnspan=2, pady=10)

if __name__ == "__main__":
    root.mainloop()

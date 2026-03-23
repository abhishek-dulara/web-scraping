import tkinter as tk
from tkinter import ttk, messagebox
import requests

# --- FUNCTION TO FETCH AND CONVERT ---
def convert_currency():
    base = base_currency.get() # Get selected base currency (e.g., USD)
    target = target_currency.get() # Get selected target currency (e.g., LKR)
    amount = amount_entry.get() # Get user input amount

    if not amount:
        messagebox.showwarning("Input Error", "Please enter an amount!")
        return

    try:
        # API URL to get live rates for the selected base currency
        url = f"https://api.exchangerate-api.com/v4/latest/{base}"
        response = requests.get(url)
        data = response.json()
        
        # Extract the specific rate for the target currency
        rate = data["rates"][target]
        
        # Calculate the final converted amount
        result = float(amount) * rate
        
        # Update the result label on the screen
        result_label.config(text=f"{amount} {base} = {result:.2f} {target}")

    except Exception as e:
        messagebox.showerror("Error", "Could not fetch data. Check your internet!")

# --- GUI SETUP ---
root = tk.Tk()
root.title("Live Currency Converter")
root.geometry("400x350")

# Header
tk.Label(root, text="Currency Converter", font=("Arial", 16, "bold")).pack(pady=10)

# Amount Entry
tk.Label(root, text="Enter Amount:").pack()
amount_entry = tk.Entry(root, font=("Arial", 12))
amount_entry.pack(pady=5)

# Selection for Base Currency (From)
tk.Label(root, text="From:").pack()
currencies = ["USD", "LKR", "INR", "GBP", "EUR", "AUD", "JPY"]
base_currency = ttk.Combobox(root, values=currencies)
base_currency.set("USD") # Set default value
base_currency.pack(pady=5)

# Selection for Target Currency (To)
tk.Label(root, text="To:").pack()
target_currency = ttk.Combobox(root, values=currencies)
target_currency.set("LKR") # Set default value
target_currency.pack(pady=5)

# Convert Button
convert_btn = tk.Button(root, text="Convert Now", command=convert_currency, bg="blue", fg="white", font=("Arial", 10, "bold"))
convert_btn.pack(pady=20)

# Result Display
result_label = tk.Label(root, text="Result will appear here", font=("Arial", 12, "bold"), fg="green")
result_label.pack(pady=10)

root.mainloop()
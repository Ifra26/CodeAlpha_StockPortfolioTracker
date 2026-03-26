stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130
}

total_investment = 0
n = int(input("How many stocks do you want to enter? "))
for i in range(n):
    stock_name = input("Enter stock name (e.g., AAPL): ").upper()
    quantity = int(input("Enter quantity: "))
    
    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        value = price * quantity
        total_investment += value
        print(f"{stock_name} value = {value}")
    else:
        print("Stock not found!")
print("\nTotal Investment Value =", total_investment)
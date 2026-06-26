# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

portfolio = {}
total_value = 0

# Number of stocks
n = int(input("Enter the number of stocks in your portfolio: "))

# Input stock details
for i in range(n):
    stock = input("\nEnter stock symbol: ").upper()

    if stock not in stock_prices:
        print("Stock not available in price list.")
        continue

    quantity = int(input("Enter quantity: "))
    portfolio[stock] = quantity

# Calculate portfolio value
print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_value += value

    print(
        f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}"
    )

print("\nTotal Portfolio Value = $", total_value)

# Save results to file
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("======================\n\n")

        for stock, quantity in portfolio.items():
            value = stock_prices[stock] * quantity
            file.write(
                f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n"
            )

        file.write(f"\nTotal Portfolio Value = ${total_value}")

    print("Report saved successfully as 'portfolio_report.txt'")
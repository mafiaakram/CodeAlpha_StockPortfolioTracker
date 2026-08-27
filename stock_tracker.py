# Stock Portfolio Tracker
# CodeAlpha Internship - Python Programming

# Store stock names and their prices in a dictionary
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOG": 150,   # Google
    "MSFT": 420,   # Microsoft
    "AMZN": 200    # Amazon
}

# Display the available stocks
print("====================================")
print("      STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable stocks:")

# Display each stock and its price
for stock in stock_prices:
    print(stock, "=", stock_prices[stock])

# Ask the user to enter a stock name
stock_name = input("\nEnter the stock name: ").upper()

# Ask the user to enter the quantity
quantity = int(input("Enter the quantity: "))

# Check whether the stock is available
if stock_name in stock_prices:

    # Get the price of the selected stock
    price = stock_prices[stock_name]

    # Calculate the total investment
    total_investment = price * quantity

    # Display the investment summary
    print("\n----- Investment Summary -----")
    print("Stock:", stock_name)
    print("Price per share:", price)
    print("Quantity:", quantity)
    print("Total investment:", total_investment)

else:

    # Display a message if the stock is not available
    print("\nSorry, this stock is not available.")
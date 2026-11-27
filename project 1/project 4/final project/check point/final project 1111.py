
print("Welcome to Solana Coin Checker")
print()

coin_name = input("Enter coin name: ")
market_cap = float(input("Enter market cap: "))
liquidity = float(input("Enter liquidity: "))

print()
print("Coin:", coin_name)
print("Market Cap: $", market_cap)
print("Liquidity: $", liquidity)

if market_cap > 0 and liquidity >= 0:
    liquidity_percent = (liquidity / market_cap) * 100
    print("Liquidity percentage:", liquidity_percent, "%")

    # Example rule that I can change later
    if liquidity < 10000:
        print("Warning: This coin has low liquidity.")
    else:
        print("No low liquidity warning from this check.")
else:
    print("Please enter valid numbers.")    
    



print("Welcome to Solana Coin Checker")
print()

coin_name = input("Enter coin name: ")
market_cap = float(input("Enter market cap: "))
liquidity = float(input("Enter liquidity: "))
volume = float(input("Enter 24-hour volume: "))

print()
print("Coin:", coin_name)
print("Market Cap: $", market_cap)
print("Liquidity: $", liquidity)
print("24-hour Volume: $", volume)

if market_cap > 0 and liquidity >= 0 and volume >= 0:
    liquidity_percent = (liquidity / market_cap) * 100
    print("Liquidity percentage:", liquidity_percent, "%")

    if liquidity < 10000:
        print("Warning: This coin has low liquidity.")
    else:
        print("No low liquidity warning from this check.")

    print()
    print("Coin Analysis")

   
    if market_cap < 10000:
        print("Extremely small market cap.")
    elif market_cap < 50000:
        print("Very small market cap.")
    elif market_cap < 100000:
        print("Small market cap.")
    elif market_cap < 500000:
        print("Lower market cap.")
    elif market_cap < 1000000:
        print("Medium market cap.")
    elif market_cap < 10000000:
        print("Larger market cap.")
    else:
        print("High market cap.")

    if liquidity < 1000:
        print("Extremely low liquidity.")
    elif liquidity < 10000:
        print("Very low liquidity.")
    elif liquidity < 25000:
        print("Low liquidity.")
    elif liquidity < 50000:
        print("Medium liquidity.")
    elif liquidity < 100000:
        print("Higher liquidity.")
    else:
        print("High liquidity.")

    
    if liquidity_percent < 5:
        print("Very low liquidity compared to market cap.")
    elif liquidity_percent < 10:
        print("Low liquidity ratio.")
    elif liquidity_percent < 20:
        print("Moderate liquidity ratio.")
    else:
        print("Higher liquidity ratio.")

   
    if volume < 1000:
        print("Very low trading volume.")
    elif volume < 10000:
        print("Low trading volume.")
    elif volume < 50000:
        print("Medium trading volume.")
    else:
        print("High trading volume.")

else:
    print("Please enter valid numbers.")
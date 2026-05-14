import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}
ticker=input("What stock would you like to know about?\n")
URL="https://query1.finance.yahoo.com/v8/finance/chart/"+str(ticker)
data = requests.get(URL, headers=headers).json()
meta = data["chart"]["result"][0]["meta"]

symbol = meta["symbol"]
name = meta["longName"]
price = meta["regularMarketPrice"]

print("Ticker:", symbol)
print("Name:", name)
print("Price:", price)


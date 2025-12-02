import sys
import requests

if len(sys.argv) != 2:
    sys.exit("Missing command-line argument")

try:
    bitcoins = float(sys.argv[1])
except ValueError:
    sys.exit("Command-line argument is not a number")

try:
    url = "https://rest.coincap.io/v3/assets/bitcoin"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    price = float(data["data"]["priceUsd"])
except requests.RequestException:
    sys.exit("API request failed")

total = bitcoins * price
print(f"${total:,.4f}")

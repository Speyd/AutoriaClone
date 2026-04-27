import requests
from decimal import Decimal

def usd_to_eth(usd: float) -> Decimal:
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": "ethereum",
        "vs_currencies": "usd"
    }

    data = requests.get(url, params=params).json()
    eth_price_usd = Decimal(str(data["ethereum"]["usd"]))

    return Decimal(str(usd)) / eth_price_usd
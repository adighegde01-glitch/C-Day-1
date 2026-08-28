# company_lookup.py

import requests


def get_symbol(company_name):
    """
    Returns the NSE Yahoo Finance symbol for a company.
    Example:
        SBI -> SBIN.NS
        Infosys -> INFY.NS
    """

    url = "https://query2.finance.yahoo.com/v1/finance/search"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    params = {
        "q": company_name,
        "quotesCount": 10,
        "newsCount": 0
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

    except requests.RequestException:
        return None

    if "quotes" not in data:
        return None

    for item in data["quotes"]:
        symbol = item.get("symbol", "")

        if symbol.endswith(".NS"):
            return symbol

    return None


# Test
if __name__ == "__main__":
    company = input("Enter company name: ")
    symbol = get_symbol(company)

    if symbol:
        print("Yahoo Symbol:", symbol)
    else:
        print("No NSE symbol found.")
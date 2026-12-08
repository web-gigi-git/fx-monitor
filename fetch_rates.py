import requests

URL = "https://api.frankfurter.dev/v1/latest"
params = {"base":"EUR","symbols":"USD,GBP"}

response = requests.get(URL, params=params, timeout=10)
print(response.status_code)
data = response.json()
print(data["date"])
for currency, rate in data["rates"].items():
    print(f"1 EUR = {rate} {currency}")
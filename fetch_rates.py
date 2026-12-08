import logging
import requests

logging.basicConfig(
    filename="fx_monitor.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

URL = "https://api.frankfurter.dev/v1/latestt"
PARAMS = {"base":"EUR","symbols":"USD,GBP"}

def fetch_rates():
    try:
        response=requests.get(URL, params=PARAMS, timeout=10)
        response.raise_for_status()
        data = response.json()
        logging.info("Fetched rates for %s", data["date"])
        return data
    except requests.exceptions.RequestException as e:
        logging.error("Request failed: %s", e)
    except (KeyError, ValueError) as e:
        logging.error("Unexpected response format: %s", e)
    return None

if __name__ == "__main__":
    data = fetch_rates()
    if data:
        print(data["date"])
        for currency, rate in data["rates"].items():
            print(f"1 EUR = {rate} {currency}")
    else:
        print("Failed, check fx_monitor.log")
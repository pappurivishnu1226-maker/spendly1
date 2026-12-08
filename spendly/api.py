import requests

URL = "https://api.frankfurter.dev/v1/latest"


def get_rate(base: str, target: str) -> float:
    base, target = base.upper(), target.upper()
    try:
        response = requests.get(
            URL, params={"base": base, "symbols": target}, timeout=10
        )
        if response.status_code in (404, 422):
            raise SystemExit(f"Unknown currency: {target}")
        response.raise_for_status()
        return response.json()["rates"][target]
    except requests.exceptions.RequestException as e:
        raise SystemExit(f"Could not fetch exchange rate: {e}")
    except KeyError:
        raise SystemExit(f"Unknown currency: {target}")
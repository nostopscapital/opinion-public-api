import requests

BASE_URL = "https://proxy.opinion.trade:8443/api/bsc/api/v2"
DEFAULT_CHAIN = 56

class OpinionClient:
    """
    Simple HTTP client for accessing Opinion.trade's public endpoints.
    Does NOT require API keys or authentication.
    """

    def __init__(self, base_url=BASE_URL, chain_id=DEFAULT_CHAIN):
        self.base = base_url
        self.chain = chain_id

    def get(self, path, params=None):
        """ HTTP GET to Opinion.trade public API."""
        if params is None:
            params = {}

        params["chainId"] = self.chain

        url = f"{self.base}{path}"
        r = requests.get(url, params=params, timeout=6)
        r.raise_for_status()
        return r.json()
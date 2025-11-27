from .client import OpinionClient

def fetch_orderbook(question_id, symbol):
    """
    Fetch the raw orderbook from Opinion.trade for a specific outcome symbol.
    """
    client = OpinionClient()

    params = {
        "symbol_types": 0,
        "question_id": question_id,
        "symbol": symbol
    }

    return client.get("/order/market/depth", params)


def derive_no_from_yes(book):
    """
    Create a synthetic NO book by inverting YES prices.
    YES ask  -> NO bid = 1 - ask
    YES bid  -> NO ask = 1 - bid
    """
    result = book["result"]

    asks = [(float(p), float(s)) for p, s in result.get("asks", [])]
    bids = [(float(p), float(s)) for p, s in result.get("bids", [])]

    no_asks = [(1 - price, size) for price, size in bids]
    no_bids = [(1 - price, size) for price, size in asks]

    return {"asks": no_asks, "bids": no_bids}


def get_full_orderbook(question_id, yes_symbol):
    """
    Fetch raw YES orderbook, derive NO, and return best 5 bids/asks for both.
    """
    raw = fetch_orderbook(question_id, yes_symbol)
    result = raw.get("result", {})

    asks = [(float(p), float(s)) for p, s in result.get("asks", [])]
    bids = [(float(p), float(s)) for p, s in result.get("bids", [])]

    asks_sorted = sorted(asks, key=lambda x: x[0])
    bids_sorted = sorted(bids, key=lambda x: x[0], reverse=True)

    top5_yes = {
        "asks": asks_sorted[:5],
        "bids": bids_sorted[:5]
    }

    no_book = derive_no_from_yes(raw)
    no_asks = sorted(no_book["asks"], key=lambda x: x[0])
    no_bids = sorted(no_book["bids"], key=lambda x: x[0], reverse=True)

    top5_no = {
        "asks": no_asks[:5],
        "bids": no_bids[:5]
    }

    return {"yes": top5_yes, "no": top5_no}
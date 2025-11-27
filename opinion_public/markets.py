from .client import OpinionClient

def list_markets(label_id=None, limit=50, page=1, sort=1):
    """
    Fetch a list of markets/topics from Opinion.trade.
    """
    client = OpinionClient()

    params = {
        "limit": limit,
        "page": page,
        "sortBy": sort,
        "isShow": 1,
        "status": 2,
        "topicType": 2,
        "indicatorType": 2
    }

    if label_id is not None:
        params["labelId"] = label_id

    return client.get("/topic", params)


def get_market_children(topic_id):
    """
    Fetch outcome data (childList) for a specific market.
    """
    client = OpinionClient()
    return client.get(f"/topic/mutil/{topic_id}")

def list_topic_labels(limit=200):
    """
    Extract labelId → labelName from the /topic endpoint.
    """
    client = OpinionClient()
    
    params = {
        "limit": limit,
        "page": 1,
        "sortBy": 1,
        "isShow": 1,
        "status": 2,
        "topicType": 2,
        "indicatorType": 2,
        "chainId": 56
    }

    data = client.get("/topic", params)
    topics = data.get("result", {}).get("list", [])

    labels = {}
    for t in topics:
        ids = t.get("labelId", [])
        names = t.get("labelName", [])
        for i, lid in enumerate(ids):
            labels[lid] = names[i] if i < len(names) else ""

    return labels
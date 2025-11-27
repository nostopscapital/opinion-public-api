# Opinion Public API (Unofficial)

This repository documents and exposes the public, undocumented HTTP endpoints used by the Opinion.trade frontend. These endpoints do not require authentication and can be used to read market data, outcomes, and raw orderbooks.

Base URL:  
`https://proxy.opinion.trade:8443/api/bsc/api/v2`

All endpoints require:  
`chainId = 56`

---

## 1. Topic Listing

Returns a list of markets (topics). This is the discovery endpoint used by the frontend.

### Endpoint
`GET /topic`

### Query Parameters

| Name           | Type | Description |
|----------------|------|-------------|
| `limit`        | int  | Number of topics to return |
| `page`         | int  | Pagination index |
| `sortBy`       | int  | Sorting code used by the frontend |
| `labelId`      | int  | Category filter (e.g., `8` for Sports) |
| `isShow`       | int  | Must be `1` for visible markets |
| `status`       | int  | Market status (`2` for active) |
| `topicType`    | int  | Always `2` |
| `indicatorType`| int  | Always `2` |
| `chainId`      | int  | Always `56` |

### Example Request
`GET /topic?limit=10&page=1&labelId=8&sortBy=1&status=2&isShow=1&topicType=2&indicatorType=2&chainId=56`

### Response Schema
```
Top-level response:
{
  "errmsg": "",
  "errno": 0,
  "result": {
    "list": [...],
    "total": <int>
  }
}

Each item in result.list[] includes fields such as:
- abstract (string)
- chainId (string)
- childList (null)
- commentCount (number)
- conditionId (string)
- content (string)
- coverUrl (string)
- createTime (number)
- creatorAddress (string)
- creatorAvatar (string)
- creatorId (number)
- creatorName (string)
- currencyAddress (string)
- cutoffTime (number)
- feeRateBps (string)
- holdNoCount (string)
- holdNoPrice (string)
- holdYesCount (string)
- holdYesPrice (string)
- incRate (string)
- incentiveFactor (object: liquidity, position, volume)
- isCreatedByAI (boolean)
- isMock (boolean)
- isResolvableByAI (boolean)
- isShow (number)
- labelId (array[int])
- labelName (array[string])
- lifecycle (null)
- noLabel (string)
- noMarketPrice (string)
- noPos (string)
- noRemainToken (string)
- questionId (string)
- resolveExpression (string)
- resolvedTime (number)
- resultPos (string)
- rules (string)
- status (number)
- thumbnailUrl (string)
- title (string)
- titleShort (string)
- topicId (number)
- totalPrice (string)
- volume (string)
- yesBuyPrice (string)
- yesLabel (string)
- yesMarketPrice (string)
- yesPos (string)
- yesRemainToken (string)
```

---

## 1.1 Topic Labels (Categories)

Returns all category labels used by the frontend (e.g., Sports, Crypto).

### Endpoint
`GET /topic/label`

### Notes
- No parameters are required.
- Each label maps to a numeric `labelId` used in `/topic` filtering.

### Response Schema
```
{
  "errmsg": "",
  "errno": 0,
  "result": [
    {
      "id": <int>,
      "labelName": <string>,
      "labelDesc": <string>,
      "sort": <int>,
      "isShow": <int>
    },
    ...
  ]
}
```

### Current Known Labels

The platform does not expose a dedicated label endpoint.  
Labels must be derived from live topics using the helper function in `opinion_public/markets.py`.

The following label mappings were observed at the time of writing:

 - 3: Crypto
 - 6: Business
 - 1: Politics
 - 100007: Pre-TGE
 - 100004: Tech
 - 8: Sports
 - 100005: Culture

These values may change. Call `list_topic_labels()` to obtain the current active set.

---

## 2. Topic Details (Multi-Outcome Markets)

Fetches topic metadata and its child outcomes. Each child entry represents an outcome within the market.

### Endpoint
`GET /topic/mutil/{topicId}`

### Path Parameter

| Name       | Description |
|------------|-------------|
| `topicId`  | Topic identifier from `/topic` |

### Notes

Each child entry in `childList` may include:

- `title`
- `questionId`
- `yesPos` (YES outcome symbol)
- `noPos` (NO outcome symbol)
- `yesBuyPrice`
- `noBuyPrice`

### Response Schema
```
Top-level structure:
{
  "errmsg": "",
  "errno": 0,
  "result": {
    "data": {
      ...topic fields...
      "childList": [...]
    }
  }
}

Each entry in childList[] includes:
- abstract (string)
- chainId (string)
- commentCount (number)
- conditionId (string)
- content (string)
- coverUrl (string)
- createTime (number)
- creatorAddress (string)
- creatorAvatar (string)
- creatorId (number)
- creatorName (string)
- currencyAddress (string)
- cutoffTime (number)
- feeRateBps (string)
- holdNoCount (string)
- holdNoPrice (string)
- holdYesCount (string)
- holdYesPrice (string)
- incRate (string)
- incentiveFactor (object: liquidity, position, volume)
- isCreatedByAI (boolean)
- isMock (boolean)
- isResolvableByAI (boolean)
- isShow (number)
- labelId (array[int])
- labelName (array[string])
- noBuyPrice (string)
- noLabel (string)
- noMarketPrice (string)
- noPos (string)
- noRemainToken (string)
- questionId (string)
- resolveExpression (string)
- resolvedTime (number)
- resultPos (string)
- rules (string)
- status (number)
- thumbnailUrl (string)
- title (string)
- titleShort (string)
- topicId (number)
- totalPrice (string)
- volume (string)
- yesBuyPrice (string)
- yesLabel (string)
- yesMarketPrice (string)
- yesPos (string)
- yesRemainToken (string)
```

---

## 3. Orderbook (Raw Depth)

Returns the CLOB orderbook for a specific outcome symbol.

### Endpoint
`GET /order/market/depth`

### Query Parameters

| Name           | Type | Description |
|----------------|------|-------------|
| `symbol_types` | int  | Always `0` |
| `question_id`  | str  | Outcome questionId |
| `symbol`       | str  | Outcome symbol (`yesPos` or `noPos`) |
| `chainId`      | int  | Always `56` |

### Notes

- The returned orderbook for YES and NO symbols is identical.  
- Opinion.trade maintains a single CLOB per competitor outcome.  
- Binary complements can be constructed manually if required:

```
NO_bid = 1 - YES_ask
NO_ask = 1 - YES_bid
```

---

## 4. Comments

Returns comments for a topic.

### Endpoint
`GET /topic/{topicId}/comment`

### Query Parameters

| Name      | Type | Description |
|-----------|------|-------------|
| `limit`   | int  | Number of comments |
| `page`    | int  | Pagination index |
| `sortBy`  | int  | Sorting code |
| `chainId` | int  | Always `56` |

### Example Request
`GET /topic/1208/comment?limit=7&page=1&sortBy=1&chainId=56`

### Response Fields

- `content`
- `creatorName`
- `creatorAvatar`
- `createTime`
- `commentId`
- `replyCount`

---

## 5. Rate Limits

No official rate limits exist. Assume soft HTTP rate limiting at the proxy level

---

## 6. Notes

- Endpoints are read only.  
- No trading or authenticated actions are exposed.  
- This project is not affiliated with Opinion.trade.  
- Endpoints may change without notice.

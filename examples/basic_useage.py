from opinion_public.markets import list_markets, list_topic_labels
from opinion_public.orderbook import fetch_orderbook, derive_no_from_yes, get_full_orderbook

print("=== Opinion Public API Example ===")

# Example: list sports markets
sports = list_markets(label_id=100004, limit=5)
print("\nSports markets:")
for m in sports["result"]["list"]:
    print(" -", m["title"])

labels = list_topic_labels(limit=200)
print("\nDiscovered Labels:")
for lid, lname in labels.items():
    print(f" - {lid}: {lname}")

print("\nOrderbook Example:")
qid = "<your_question_id_here>"
yes_symbol = "<your_yes_symbol_here>"
ob = get_full_orderbook(qid, yes_symbol)
print("YES Top 5 Asks/Bids:")
print(ob["yes"]) 
print("NO Top 5 Asks/Bids:")
print(ob["no"]) 
from collections import Counter

logs = ["E500", "E404", "E500", "E200", "E404", "E500", "E503"]
k = 2


def top_k_frequency_counter_v1(items: dict, k: int) -> list:
    # Counting the items
    items_counter = {}
    for item in items:
        items_counter[item] = items_counter.get(item, 0) + 1

    # sorting the items counter
    sorted_counter = sorted(items_counter.items(), key=lambda x: x[1], reverse=True)

    # get the top k
    top_k_items = [item for item, _ in sorted_counter[:k]]

    return top_k_items


def top_k_frequent_counter_v2(items, k):
    counts = Counter(items)
    # most_common(k) returns [(item, count), ...] sorted descending
    return [item for item, count in counts.most_common(k)]


def get_duplicates(items):
    counts = Counter(items)
    return [item for item, count in counts.items() if count > 1]


# Or using dict.get()
def get_duplicates_dict(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return [item for item, count in counts.items() if count > 1]

from collections import defaultdict

data = [
    {"site": "Mumbai", "amount": 500},
    {"site": "Pune", "amount": 300},
    {"site": "Mumbai", "amount": 200},
]


def total_by_site_v1(records):
    totals = {}
    for record in records:
        site = record["site"]
        totals[site] = totals.get(site, 0) + record["amount"]
    return totals


def total_by_site_v2(records):
    totals = defaultdict(int)
    print(totals)
    for record in records:
        totals[record["site"]] += record["amount"]
        print(totals)
    return dict(totals)


def group_and_sum_by_site(records):
    grouped = defaultdict(list)
    for record in records:
        grouped[record["site"]].append(record["amount"])

    # Sum each site's list
    totals = {site: sum(amounts) for site, amounts in grouped.items()}
    return dict(grouped), totals


# Example
grouped_amounts, site_totals = group_and_sum_by_site(data)

print(grouped_amounts)
# Output: {'Mumbai': [500, 200], 'Pune': [300]}

print(site_totals)
# Output: {'Mumbai': 700, 'Pune': 300}

print(total_by_site_v2(data))
# Output: {'Mumbai': 700, 'Pune': 300}
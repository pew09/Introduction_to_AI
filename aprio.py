from itertools import combinations

transactions = [
    {'pen','notebook','eraser'},
    {'pen','notebook'},
    {'notebook','eraser'},
    {'pen','eraser'},
    {'pen','notebook','eraser'}
]

min_support = 2

def get_support(itemset):
    count = 0
    for t in transactions:
        if itemset.issubset(t):
            count += 1
    return count

items = set().union(*transactions)

frequent = []

for i in range(1,4):
    for combo in combinations(items,i):
        itemset = set(combo)
        support = get_support(itemset)
        if support >= min_support:
            frequent.append((itemset,support))

print("Frequent Itemsets:")
for item in frequent:
    print(item)
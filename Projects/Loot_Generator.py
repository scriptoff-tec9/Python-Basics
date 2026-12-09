import random
from collections import Counter

loot_items = ["Common Item", "Uncommon Item", "Rare Item", "Epic Item", "Legendary Item"]
loot_weights = [55, 27, 12.5, 4.5, 1]



sample_size = 1000
y = sample_size / 100
legendary_count = 0
for i in range(100000):
    random.seed(i)
    loot = random.choices(loot_items, weights=loot_weights, k=sample_size)
    loot = Counter(loot)
    total_weight = sum(loot_weights)
    expected_percentage = dict(zip(loot_items, loot_weights))
    actual_weight = [loot[item] for item in loot_items]
    actual_percentage = [weight / y for weight in actual_weight]
    actual_percentage = dict(zip(loot_items, actual_percentage))
    if legendary_count < loot["Legendary Item"]:
        legendary_count = loot["Legendary Item"]
        best_seed = i

print(f"Maximum Legendary Items Found: {legendary_count} in Seed: {best_seed}")

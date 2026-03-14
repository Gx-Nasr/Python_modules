print("=== Player Inventory System ===\n")

print("=== Alice's Inventory ===")

Alice = {
    "sword": {"typ": "weapon", "val": "rare", "q": 1, "prix": 500},
    "potion": {"typ": "consumable", "val": "common", "q": 5, "prix": 50},
    "shield": {"typ": "armor", "val": "uncommon", "q": 1, "prix": 200}
}
total_value = 0
total_items = 0
categories = ""

i = len(Alice)

for item, info in Alice.items():

    sub_total = info['q'] * info['prix']

    total_value += sub_total

    total_items += info['q']

    categories += f"{info['typ']}({info['q']})"
    if i > 1:
        categories += ", "
        i -= 1
    print(f"{item} ({info['typ']}, {info['val']}): {info['q']}x @ "
          f"{info['prix']} gold each = {sub_total} gold")

print()

print(f"Inventory value: {total_value} gold")
print(f"Item count: {total_items} items")
print(f"Categories: {categories}")

print()

print("=== Transaction: Alice gives Bob 2 potions ===")

give_qty = 2
bob = {}
if Alice["potion"]["q"] >= give_qty:
    Alice["potion"]["q"] -= give_qty

    bob["potion"] = {
        "typ": Alice["potion"]["typ"],
        "val": Alice["potion"]["val"],
        "prix": Alice["potion"]["prix"],
        "q": give_qty
    }

    print("Transaction successful!")
else:
    print("Transaction failed")

print()

print("=== Updated Inventories ===")
print(f"Alice potions: {Alice['potion']['q']}")
print(f"Bob potions: {bob['potion']['q']}")

print()

print("=== Inventory Analytics ===")

total_items_alice = 0
total_value_alice = 0

for item, info in Alice.items():

    sub_total = info['q'] * info['prix']

    total_value_alice += sub_total

    total_items_alice += info['q']


total_items_bob = 0
total_value_bob = 0

for item, info in bob.items():

    sub_total = info['q'] * info['prix']

    total_value_bob += sub_total

    total_items_bob += info['q']

if total_value_alice > total_value_bob:
    print(f"Most valuable player: Alice ({total_value_alice} gold)")
else:
    print(f"Most valuable player: Bob ({total_value_bob} gold)")

if total_items_alice > total_items_bob:
    print(f"Most items: Alice ({total_items_alice} items)")
else:
    print(f"Most items: Bob ({total_items_bob} items)")

bob["magic_ring"] = {"typ": "weapon", "val": "rare", "q": 1, "prix": 1000}

rare_list = []
for item, info in Alice.items():
    if info['val'] == "rare":
        rare_list.append(item)

for item, info in bob.items():
    if info['val'] == "rare":
        rare_list.append(item)

i = len(rare_list)
j = 0
rare_str = ""
while j < i:
    rare_str += rare_list[j]
    if j < i - 1:
        rare_str += ", "
    j += 1

print(f"Rarest items: {rare_str}")

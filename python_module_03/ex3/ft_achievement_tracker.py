alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
charlie = {'level_10', 'treasure_hunter', 'boss_slayer',
           'speed_demon', 'perfectionist'}

print("=== Achievement Tracker System ===\n")
print(f"Player alice achievements: {alice}")
print(f"Player bob achievements: {bob}")
print(f"Player charlie achievements: {charlie}")
print("\n=== Achievement Analytics ===")

all_unique = alice.union(bob, charlie)
print(f"All unique achievements: {all_unique}")
print(f"Total unique achievements: {len(all_unique)}\n")

common_all = alice.intersection(bob, charlie)
print(f"Common to all players: {common_all}")

only_alice = alice.difference(bob, charlie)
only_bob = bob.difference(alice, charlie)
only_charlie = charlie.difference(alice, bob)
rare = only_alice.union(only_bob, only_charlie)

print(f"Rare achievements (1 player): {rare}")

alice_vs_bob = alice.intersection(bob)
print(f"\nAlice vs Bob common: {alice_vs_bob}")
alice_uniq = alice.difference(bob)
print(f"Alice unique: {alice_uniq}")
bob_uniq = bob.difference(alice)
print(f"Bob unique: {bob_uniq}")

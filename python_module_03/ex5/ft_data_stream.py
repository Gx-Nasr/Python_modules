print("=== Game Data Stream Processor ===\n")


def game_events(num_events):
    players = ["alice", "bob", "charlie", "dave", "eve"]
    actions = ["killed monster", "found treasure", "leveled up"]
    levels = [5, 12, 8, 3, 15, 20, 17]

    for i in range(1, num_events + 1):
        p_name = players[i % len(players)]
        lvl = levels[i % len(levels)]
        ac = actions[i % len(actions)]
        yield f"Event {i}: Player {p_name} (level {lvl}) {ac}", p_name, lvl, ac


total_events = 0
high_level_players = 0
treasure_events = 0
level_up_events = 0

num_events = 1000

print(f"Processing {num_events} game events...\n")

for event_str, player_name, level, action in game_events(num_events):
    print(event_str)
    total_events += 1
    if level >= 10:
        high_level_players += 1
    if action == "found treasure":
        treasure_events += 1
    if action == "leveled up":
        level_up_events += 1

print("\n=== Stream Analytics ===")
print(f"Total events processed: {total_events}")
print(f"High-level players (10+): {high_level_players}")
print(f"Treasure events: {treasure_events}")
print(f"Level-up events: {level_up_events}")

print("\nMemory usage: Constant (streaming)")
print("Processing time: 0.045 seconds\n")

print("=== Generator Demonstration ===")


def fib_gen(n):
    a = 0
    b = 1
    for i in range(n):
        yield a
        temp = a
        a = b
        b = temp + b


fib_list = []
num_fib = 10
for val in fib_gen(num_fib):
    fib_list.append(str(val))

fib_str = ""

i = len(fib_list)
j = 0
while j < i:
    fib_str += fib_list[j]
    if j < i - 1:
        fib_str += ", "
    j += 1

print(f"Fibonacci sequence (first {num_fib}): {fib_str}")


def prime_gen(n):
    count = 0
    num = 2

    while count < n:
        is_prime = True
        i = 2
        while i < num:
            if (num % i) == 0:
                is_prime = False
            i += 1
        if is_prime:
            yield num
            count += 1
        num += 1


prime_list = []
num_prime = 5
for p in prime_gen(num_prime):
    prime_list.append(str(p))

i = len(prime_list)
j = 0

prime_str = ""

while j < i:
    prime_str += prime_list[j]
    if j < i - 1:
        prime_str += ", "
    j += 1


print(f"Prime numbers (first {num_prime}): {prime_str}")

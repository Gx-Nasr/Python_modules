import sys

print("=== Player Score Analytics ===")
if len(sys.argv) > 1:
    i = 1
    total = 0
    arg_count = len(sys.argv)
    nb_list = []
    while i < arg_count:
        try:
            x = int(sys.argv[i])
            nb_list.append(x)
        except ValueError:
            print(f"oops, I typed ’{sys.argv[i]}’ instead of '1000'")
        i += 1
    print(f"Scores processed: {nb_list}")
    total = sum(nb_list)
    print(f"Total players: {len(nb_list)}")
    print(f"Total score: {total}")
    print(f"Average score: {total/len(nb_list)}")
    print(f"High score: {max(nb_list)}")
    print(f"Low score: {min(nb_list)}")
    print(f"Score range: {max(nb_list) - min(nb_list)}")
else:
    print("No scores provided. Usage: python3 ft_score_analytics.py"
          " <score1> <score2> ...")

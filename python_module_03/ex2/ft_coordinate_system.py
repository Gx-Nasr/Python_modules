import math

print("=== Game Coordinate System ===\n")

pos1 = (10, 20, 5)
print(f"Position created: {pos1}")

dis1 = 0
for i in pos1:
    dis1 += i**2

dis1 = math.sqrt(dis1)
print(f"Distance between (0, 0, 0) and {pos1}: {dis1:.2f}\n")


str_nb = "3,4,0"
print(f'Parsing coordinates: "{str_nb}"')

list_nb = str_nb.split(',')

pos2 = (int(list_nb[0]), int(list_nb[1]), int(list_nb[2]))

print(f"Parsed position: {pos2}")

dis2 = 0
for i in pos2:
    dis2 += i**2

dis2 = math.sqrt(dis2)
print(f"Distance between (0, 0, 0) and {pos2}: {dis2:.1f}\n")

str_inv = "abc,def,ghi"
print(f'Parsing invalid coordinates: "{str_inv}"')

try:
    list_c = str_inv.split(',')
    pos3 = (int(list_c[0]), int(list_c[1]), int(list_c[2]))
except ValueError as e:
    print(f"Error parsing coordinates: {e}")
    print(f'Error details - Type: ValueError, Args: ("{e}",)\n')

print("Unpacking demonstration:")
x = pos2[0]
y = pos2[1]
z = pos2[2]
print(f"Player at x={x}, y={y}, z={z}")
print(f"Coordinates: X={x}, Y={y}, Z={z}")

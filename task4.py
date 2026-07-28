apples = list(map(int, input("Enter apples: ").split()))
capacity = list(map(int, input("Enter box capacities: ").split()))

total_apples = sum(apples)

capacity.sort(reverse=True)

boxes = 0
current = 0

for value in capacity:
    current += value
    boxes += 1

    if current >= total_apples:
        break

print("Minimum boxes:", boxes)
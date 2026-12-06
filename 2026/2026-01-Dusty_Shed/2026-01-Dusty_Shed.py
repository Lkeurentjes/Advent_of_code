with open(r'2026\2026-01-Dusty_Shed\2026-01-Dusty_Shed.txt') as f:
    lines = [int(line) for line in f.read().splitlines()]

def top_products(lines, stop = 3, top = True):
    counts = {}
    for line in lines:
        counts[line] = counts.get(line, 0) + 1

    sorted_by_values = dict(sorted(counts.items(), key=lambda item: item[1], reverse=top))
    answer = 1
    for i, (gizmo_id, count) in enumerate(sorted_by_values.items()):
        if i >= stop:
            return answer
        answer *= gizmo_id


print("Part 1:, multiplication of top products is:", top_products(lines))
print("Part 2:, multiplication of bottom products is:", top_products(lines, top=False))
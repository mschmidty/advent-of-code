from pathlib import Path

key = list("roygbv")

# puz_path = Path("2026/day-2/day-2-test.txt")
puz_path = Path("2026/day-2/day-2.txt")

raw_data = puz_path.read_text(encoding="utf-8").rstrip("\n")
# raw_data = "rybryb"
# raw_data = "obbvb"
# raw_data = "roygbv"
# raw_data = "vbgyor"
# raw_data = "vrvbvg"
# raw_data = "groovyyoyo"
# raw_data = "roygbvroygbvroygbv"

data_ar = list(raw_data)

test_answer = 35


def get_distance(data, key, start_position):
    counter = []
    position = start_position

    for item in data:
        cur_position = key.index(item)

        if cur_position - position < 1:
            left_over = len(key) - position
            traveled = cur_position + left_over
        else:
            traveled = cur_position - position

        position = cur_position

        counter.append(traveled)

    return sum(counter)


sol_1_answer = get_distance(data=data_ar, key=key, start_position=0)

print(sol_1_answer)

## Part 2
new_order = []
the_rest = data_ar
cur_col = key[0]
while len(the_rest) > 0:
    get_all = [x for x in the_rest if x == cur_col]
    the_rest = [x for x in the_rest if x != cur_col]

    new_order.extend(get_all)

    while cur_col not in the_rest and len(the_rest) > 0:
        cur_index = key.index(cur_col)
        cur_col = key[(cur_index + (len(key) - 1)) % len(key)]


sol_2 = get_distance(data=new_order, key=key, start_position=0)
print(sol_2)

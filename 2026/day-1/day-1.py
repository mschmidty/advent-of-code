from pathlib import Path

import numpy as np

# puz_path = Path("2026/day-1/day-1-test.txt")
puz_path = Path("2026/day-1/day-1.txt")
raw_data = puz_path.read_text(encoding="utf-8").splitlines()

raw_data_np = np.array(raw_data)

values, counts = np.unique(raw_data_np, return_counts=True)

top_indeces = np.argsort(counts)[::-1][:3]

top_values = np.array(values[top_indeces]).astype(int)

solution_1 = np.prod(top_values)

# print(solution_1)

low_indeces = np.argsort(counts)[:3]

low_values = values[low_indeces].astype(int)

solution_2 = np.prod(low_values)

print(solution_2)

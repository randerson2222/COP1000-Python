import random
import csv

min_int = 1
max_int = 100
num_ints = 100
filename = "data.csv"
header = "Value"

with open(filename, mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow([header])
    for _ in range(num_ints):
        writer.writerow([random.randint(min_int, max_int)])

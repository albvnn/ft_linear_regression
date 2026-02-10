import numpy as np
import csv

def data_normalized():
    raw_data = []
    with open("data.csv", newline='') as f:
        lines = f.readlines()
        for i in lines[1:]:
            value = i.split(',')
            raw_data.append([int(value[0]), int(value[1])])

    mileages = [row[0] for row in raw_data]
    prices = [row[1] for row in raw_data]

    min_x, max_x = min(mileages), max(mileages)
    min_y, max_y = min(prices), max(prices)

    normalized_matrix = []
    for m, p in raw_data:
        norm_m = (m - min_x) / (max_x - min_x)
        norm_p = (p - min_y) / (max_y - min_y)
        normalized_matrix.append([norm_m, norm_p])

    return normalized_matrix, (min_x, max_x, min_y, max_y)


from linear_regression import LinearRegression
from utils import data_normalized


def training(learningRate=0.1, iterations=1000):
    data, params = data_normalized()
    min_x, max_x, min_y, max_y = params

    lr = LinearRegression()
    m = len(data)

    for _ in range(iterations):

        sum0 = 0
        sum1 = 0

        for i in range(0, m):
            predict = lr.estimatePrice(data[i][0])
            error = predict - data[i][1]

            sum0 += error
            sum1 += error * data[i][0]
        
        lr.t0 -= learningRate * (1/m) * sum0
        lr.t1 -= learningRate * (1/m) * sum1

    final_t1 = lr.t1 * (max_y - min_y) / (max_x - min_x)
    final_t0 = min_y + (lr.t0 * (max_y - min_y)) - (final_t1 * min_x)

    lr.t0 = final_t0
    lr.t1 = final_t1

    return lr
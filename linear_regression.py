class LinearRegression:
    def __init__(self, t0=0, t1=0):
        self.t0 = t0
        self.t1 = t1

    def estimatePrice(self, mileage):
        return self.t0 + (self.t1 * mileage)
    
lr = LinearRegression(0, 0)
print(lr.estimatePrice(10))
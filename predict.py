from linear_regression import LinearRegression
from train import training

linearRegressionUsed = training(0.1)

askedMileage = input("Enter a mileage to estime the price of the car : ")

estimatedPrice = linearRegressionUsed.estimatePrice(int(askedMileage))

print(f"The price estimated for a car with {askedMileage} km is : {estimatedPrice} €")

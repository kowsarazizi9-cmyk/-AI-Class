import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

X = np.array([
    [160, 50, 20, 1],
    [165, 55, 22, 2],
    [170, 65, 25, 2],
    [175, 70, 30, 3],
    [155, 48, 19, 1],
    [180, 80, 35, 3],
    [168, 60, 28, 2],
    [172, 75, 40, 1],
    [158, 52, 23, 2],
    [185, 90, 32, 3],
    [162, 58, 26, 1],
    [178, 78, 29, 2],
    [166, 62, 24, 3],
    [170, 68, 45, 1],
    [175, 72, 33, 2],
    [160, 55, 38, 1],
    [182, 85, 27, 3],
    [168, 65, 31, 2],
    [155, 50, 29, 1],
    [180, 82, 42, 2]
])

y = np.array([
    1900, 2100, 2300, 2600, 1850,
    2800, 2250, 2200, 2050, 3000,
    1950, 2550, 2500, 2050, 2450,
    1900, 2900, 2350, 1900, 2500
])

model = LinearRegression()

model.fit(X, y)

new_person = [[170, 65, 25, 2]]

prediction = model.predict(new_person)

print("Daily Calories : ")
print(round(prediction[0]), "Calori")

weight = X[:, 1]
X_line = X.copy()
X_line[:, 0] = 170
X_line[:, 2] = 25
X_line[:, 3] = 2

y_line = model.predict(X_line)

errors = y - y_line
print("Person errors :")
print(errors)

sort_index = np.argsort(weight)

plt.scatter(weight, y, color="blue", label="Actual Data")

plt.plot(weight[sort_index],
         y_line[sort_index],
         color="red",
         label="Regression Line")

plt.vlines(weight, y_line, y,color="green",label="Errors")

plt.xlabel("Weight")
plt.ylabel("Calories")
plt.title("Linear Regression")

plt.legend()
plt.grid()
plt.show()

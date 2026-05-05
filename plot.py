import matplotlib.pyplot as plt 

#наше уравнение фукции
def f(x):
    return (x**5) + x**4 + x**3

x_point = []
y_point = []

min = int(input("Введите минамальное значение x: "))
max = int(input("Введите максимальное значение x: "))

#цикл, при помощи которого записываем в списки x_point и y_point значения точек
for x in range(min, max + 1):
    x_point.append(x)
    y_point.append(f(x))

print("х будет принимать следующие значения:", x_point)
print("y будет принимать следующие значения:", y_point)

plt.plot(x_point, y_point)
plt.show()
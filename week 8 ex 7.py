import matplotlib.pyplot as plt


def coordinates():
    x = float(input("Please enter the x coordinate: "))
    y = float(input("Please enter the y coordinate: "))
    return x, y


def path():
    print("Retrieving Path....!")
    x_values = []
    y_values = []

    for i in range(3):
        x, y = coordinates()
        x_values.append(x)
        y_values.append(y)

    return x_values, y_values


def run():
    x_values, y_values = path()
    plt.plot(x_values, y_values, "ro--")
    plt.xlabel("x values")
    plt.ylabel("y values")
    plt.show()


run()

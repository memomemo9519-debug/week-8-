import matplotlib.pyplot as plt


x = [1, 1, 6, 6, 1]
y = [1, 6, 6, 1, 1]

middle_x = [2, 5, 5, 2, 2]
middle_y = [2, 2, 5, 5, 2]

inner_x = [3, 4, 4, 3, 3]
inner_y = [3, 3, 4, 4, 3]

plt.plot(x, y, "r-o", label="Outer")
plt.plot(middle_x, middle_y, "g-o", label="Middle")
plt.plot(inner_x, inner_y, "b-o", label="Inner")

plt.xlabel("X values")
plt.ylabel("Y values")
plt.legend()
plt.axis("equal")
plt.show()

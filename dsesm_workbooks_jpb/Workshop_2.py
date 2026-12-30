import numpy as np
#import pandas as pd
import matplotlib.pyplot as plt

# create array
# square brackets are base python list
a = np.array([9, 0, 2, 1, 0])
a

# create two-dimensional array, set data type
b = np.array([[5, 3, 1, 9], [9, 2, 3, 0]], dtype=np.float64)
print(b)

print(b.shape)

demand = np.array([320, 340, 390, 410, 380, 360])
hours = np.arange(6)

plt.plot(hours, demand)
plt.xlabel("Hours")

# Exercise 1:
ex1 = np.arange(200, 301, 20)
print(ex1)
print("Array type is " + str(ex1.dtype))

# Exercise 2:
ex2 = np.linspace(15, 25, 11)
print(ex2)

# Exercise 3:
demand = np.arange(300, 481, 20)
print("First three values are " + str(demand[:3]))
print("Last three values are " + str(demand[-3:]))

# Exercise 4: 
temp = np.array([10,12,15,20,25])
print("Heating demand based on temp: " + str(1000 - (20*temp))) 

# Exercise 5:
dmd = np.array([[300,320,340],
                [280,300,310],
                [260,270,290]])

sf = np.array([0.9,1.0,1.1])

print(dmd*sf)


# Exercise 6:
ws = np.arange(10,26,5)
print(ws)
print("Avg wind speed is " + str(ws.mean()))
print("Min wind speed is " + str(ws.min()))
print("Max wind speed is " + str(ws.max()))


# Exercise 7:
dmd = np.array([400, 420, 450, 480, 500, 520, 550, 580])
gen = np.array([300, 350, 400, 450, 480, 500, 530, 600])

fig, ax = plt.subplots()
ax.plot(range(8),dmd, label = "Demand")
ax.plot(range(8),gen, label = "Generation")
ax.set(xlabel = "Hours", ylabel = "kWh")
plt.legend()
fig.suptitle("Hourly Energy Generation and Demand")
fig.show()


# Exercise 8:
demand = np.array([300, 320, 340, 360, 380, 400])
price = np.array([50, 55, 60, 65, 70, 75])

fig2, ax2 = plt.subplots(1,2)
ax2[0].plot(demand)
ax2[1].plot(price)
ax2[0].set_title("Energy Demand")
ax2[1].set_title("Price")

plt.grid()
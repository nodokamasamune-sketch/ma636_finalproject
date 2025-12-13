import numpy as np
from scipy.stats import qmc
from model import model
import matplotlib.pyplot as plt

# data:
day = np.array([
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 26, 27, 28, 29, 30, 31, 33, 34
])

count = np.array([
1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 10, 20, 61, 64, 70, 135, 174, 218, 285, 355, 454, 542, 621, 634, 691
])

best_a = 0.0002912649807089655 
best_b = 0.0005233065383929664
'''
plt.rcParams["figure.figsize"] = (14, 10) # 7 inches wide, 5 inches tall
plt.plot(model(np.arange(35), best_a, best_b), color='darkblue', linewidth = 6, label='Model')
plt.scatter(day, count, c='limegreen', s=100, label='Diamond Princess Data')
plt.xlabel('Time (Days)')
plt.ylabel('Total COVID-19 Cases')
plt.title('Real vs. Simulated COVID-19 Outbreak on the Diamond Princess')
plt.grid(True)
plt.legend()
plt.show()
'''
finalcounts_30 = np.empty(shape=500)
finalcounts_34 = np.empty(shape=500)

for i in range(500):
    m = model(np.arange(34), best_a, best_b)
    finalcounts_30[i] = m[-1]
    finalcounts_34[i] = m[-5]


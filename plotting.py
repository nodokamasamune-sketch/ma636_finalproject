import numpy as np
import matplotlib.pyplot as plt

from model import model
import covidConstants as cons

# real Diamond Princess data:
day = cons.real_day
count = cons.real_counts

# best fit parameters
best_a = 0.00037908552087941515 # single exposure probability
best_b = 0.00040979789048154597 # max interaction proportion

# arrays to collect days
finalcounts_30 = np.empty(shape=500)
finalcounts_34 = np.empty(shape=500)

# generating data
for i in range(500):
    m = model(np.arange(34), best_a, best_b)
    finalcounts_34[i] = m[-1]
    finalcounts_30[i] = m[-5]


# calculating + plotting cases after 30 days
mean = np.mean(finalcounts_30)
std = np.std(finalcounts_30, ddof=1)
std_error = std / 500
c1, c2 = np.percentile(finalcounts_30, [2.5, 97.5]) # 95% CI
print(mean, c1, c2)

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
heights, bins, patches = plt.hist(finalcounts_34, bins=50, color='skyblue', alpha=0.6)
plt.axvline(621, label='Actual Number of Cases')
plt.axvline(mean, color='blue', linestyle='solid', label='Average Number of Simulated Cases')
plt.axvline(c1, color='red', linestyle='dashed')
plt.axvline(c2, color='red', linestyle='dashed')
max_height = np.max(heights)
plt.fill_betweenx([0, max_height], c1, c2, color='red', alpha=0.1, label='95% CI Area')
plt.xlabel('COVID Cases')
plt.ylabel("Frequency")
plt.title('COVID Cases Predicted vs. Actual on Day 30')
plt.legend()
plt.grid()
plt.savefig('diamondprincessday30.png')
plt.show()


# calculating and plotting cases after 34 days
mean4 = np.mean(finalcounts_34)
std4 = np.std(finalcounts_34, ddof=1)
std_error4 = std4 / 500
c14, c24 = np.percentile(finalcounts_34, [2.5, 97.5]) # 95% CI
print(mean4, c14, c24)

plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
heights, bins, patches = plt.hist(finalcounts_34, bins=50, color='skyblue', alpha=0.6)
plt.axvline(691, label='Actual Number of Cases')
plt.axvline(mean4, color='blue', linestyle='solid', label='Average Number of Simulated Cases')
plt.axvline(c14, color='red', linestyle='dashed')
plt.axvline(c24, color='red', linestyle='dashed')
max_height = np.max(heights)
plt.fill_betweenx([0, max_height], c14, c24, color='red', alpha=0.1, label='95% CI Area')
plt.xlabel('COVID Cases')
plt.ylabel("Frequency")
plt.title('COVID Cases Predicted vs. Actual on Day 34')
plt.legend()
plt.grid()
plt.savefig('diamondprincessday34.png')
plt.show()
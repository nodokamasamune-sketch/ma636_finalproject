import numpy as np
from scipy.stats import qmc
from model import model
import matplotlib.pyplot as plt

#good value 0.00017886756323617724 0.0008668475187414786
#0.004246498659277143 3.2709192751880004e-05
#2.679086861478045e-05 0.007311961102923535

# data:
day = np.array([
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 26, 27, 28, 29, 30, 31, 33, 34
])

count = np.array([
1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 10, 20, 61, 64, 70, 135, 174, 218, 285, 355, 454, 542, 621, 634, 691
])
'''
#Generation of samples of paramter sets
nparams = 2 #no. of parameters
nsample = 100 #no. of samples
sampler = qmc.LatinHypercube(d=nparams)
sample = sampler.random(n=nsample)

#Uniform sampling
min_vals = [0.0001, 0.0001] #minimum values of parameters - get from Jordan
max_vals = [0.0015, 0.0008] #maximum values of parameters - get from Jordan
l_bounds = np.array(min_vals)
u_bounds = np.array(max_vals)
sample_params = qmc.scale(sample, l_bounds, u_bounds)
a_sample = sample_params[:,0]
b_sample = sample_params[:,1]

gen_data = []

for i in range(nsample):
    a = a_sample[i]
    b = b_sample[i]
    #print(a,b)
    model_data = model(day, a, b)
    gen_data.append(model_data)

#print(gen_data)
# calculate residualsfor
residuals = np.empty(nsample)

for i in range(nsample):
    rs = []
    for k in range(len(day)):
        c_real = count[k]
        #c_gen = counts_generated[np.where(days_generated == day[i])] # handles the days w/ no data
        c_gen = gen_data[i][k]
        r = (c_real - c_gen)**2 / np.abs(c_real) # residual calculation- could be tweaked
        rs.append(r)
    residuals[i] = (np.sum(rs) / len(day))

print(residuals.min)
ind = np.argmin(residuals)

#ind = residuals.find(res_min)

best_a, best_b = a_sample[ind], b_sample[ind]

print(best_a, best_b)

plt.plot(model(best_a, best_b), label='Model Data')
plt.scatter(day, count, c='green', label='Diamond Princess Data')
plt.grid()
plt.legend()
plt.xlabel('Time (Days)')
plt.ylabel('Total COVID-19 Cases')
plt.title('Real vs. Simulated COVID-19 Outbreak on the Diamond Princess')
plt.savefig('sim.png')
plt.show()
#print(len(day), len(count))

#best_a = 0.0009096445488561766
#best_b = 0.00013498514524422313
#plt.rcParams['font.size'] = 30
#plt.rcParams['font.family'] = 'serif'
#plt.rcParams['font.serif'] = ['Times New Roman']
'''
best_a = 0.00031
best_b = 0.0289

print(model(np.arange(35), best_a, best_b)[-6])
print(model(np.arange(35), best_a, best_b)[-6])
print(model(np.arange(35), best_a, best_b)[-6])
print(model(np.arange(35), best_a, best_b)[-6])
print(model(np.arange(35), best_a, best_b)[-6])
print(model(np.arange(35), best_a, best_b)[-6])

plt.rcParams["figure.figsize"] = (14, 10) # 7 inches wide, 5 inches tall
plt.plot(model(np.arange(35), best_a, best_b), color='darkblue', linewidth = 6, label='Model')
#plt.plot(model(np.arange(35), best_a, 1), color='red', linewidth = 6, label='Model')
plt.scatter(day, count, c='limegreen', s=100, label='Diamond Princess Data')
plt.xlabel('Time (Days)')
plt.ylabel('Total COVID-19 Cases')
plt.title('Real vs. Simulated COVID-19 Outbreak on the Diamond Princess')
plt.grid(True)
plt.legend()
plt.savefig('sim_2.png', dpi=600)
plt.show()


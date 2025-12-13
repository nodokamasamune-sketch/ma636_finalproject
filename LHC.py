'''
Code for running latin hypercube to manually sweep two parameters.
'''

# general packages
import numpy as np
from scipy.stats import qmc
import matplotlib.pyplot as plt

# project packages
from model import model
import covidConstants as cons


# real Diamond Princess data:
day = cons.real_day
count = cons.real_counts

# Generation of samples of paramter sets
nparams = 2 #no. of parameters
nsample = 10000 #no. of samples
sampler = qmc.LatinHypercube(d=nparams)
sample = sampler.random(n=nsample)

# Uniform sampling
min_vals = [0.0001, 0.0001] # minimum values of parameters
max_vals = [0.0015, 0.0008] # maximum values of parameters
l_bounds = np.array(min_vals)
u_bounds = np.array(max_vals)
sample_params = qmc.scale(sample, l_bounds, u_bounds)
a_sample = sample_params[:,0] # infection parameter
b_sample = sample_params[:,1] # interactions parameter

# running model
gen_data = []
for i in range(nsample):
    a = a_sample[i]
    b = b_sample[i]
    model_data = model(day, a, b)
    gen_data.append(model_data)

# calculate residuals
residuals = np.empty(nsample)
for i in range(nsample):
    rs = []
    for k in range(len(day)):
        c_real = count[k]
        c_gen = gen_data[i][k]
        r = (c_real - c_gen)**2 / np.abs(c_real) # residual calculation
        rs.append(r)
    residuals[i] = (np.sum(rs) / len(day))

# find best fit parameter --> minimize residual
ind = np.argmin(residuals)
best_a, best_b = a_sample[ind], b_sample[ind]

print(best_a, best_b)

# plotting model vs data + saving
plt.rcParams["figure.figsize"] = (14, 10) 
plt.plot(model(np.arange(35), best_a, best_b), color='darkblue', linewidth = 6, label='Model')
plt.scatter(day, count, c='limegreen', s=100, label='Diamond Princess Data')
plt.xlabel('Time (Days)')
plt.ylabel('Total COVID-19 Cases')
plt.title('Real vs. Simulated COVID-19 Outbreak on the Diamond Princess')
plt.grid(True)
plt.legend()
plt.savefig('sim_2.png', dpi=600)
plt.show()


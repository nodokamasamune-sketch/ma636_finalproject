'''
Runs model generation once.
'''

# general packages
import numpy as np
import matplotlib.pyplot as plt

# project packages
import model
import covidConstants as cons

# retrieving real data
x_real = cons.real_day
y_real = cons.real_counts

# plotting
plt.plot(x_real, y_real, 'o')
x = np.arange(35)
y = model.model(x,0.001, 0.00016385714285714286) # running model
plt.plot(x, y)
plt.plot()
plt.show()

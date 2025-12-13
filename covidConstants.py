'''
Constants for modeling.
'''
# package imports
import numpy as np

#singleExposureProb = .0148 #find in literature
infectionDuration = 5 #find in literature
incubationPeriod = 5 #find in literature
pop_size = 3711
days = 35
start_infected = 1

# real Diamond Princess data
real_day = np.array([
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24, 26, 27, 28, 29, 30, 31, 34
])

real_counts = np.array([
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 10, 20, 61, 64, 70, 135, 174, 218, 285, 355, 454, 542, 621, 634,
    691
])
import scipy.stats as stats
import numpy as np
import matplotlib.pyplot as plt
import csv

"""
dS/dt=-β×S(t)/N×I(t)
dI/dt=β×S(t)/N×I(t)-γI(t)
dR/dt=γ×I(t)
"""
"""
Todo:
Implement Eulers Method or Rk4
Find prediction error
estimate beta from data (10 days)
use beta to predict full 120 days

"""

def read_csv(file_path):
    data=csv.DictReader(open(file_path))
    return [row for row in data]



def simulate_flu_spread():
    pass


if __name__ == "__main__":
    uninfected_pop=7990
    infected_pop=10
    recovered_pop=0
    vacinated_pop=0 #Either 0, 0.2, 0.4
    Gamma=0.1

    

    #Solve Beta, then use beta for the 120 days


    simulate_flu_spread()


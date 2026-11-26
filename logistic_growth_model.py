import numpy as np
import matplotlib.pyplot as plt
import csv
import scipy.stats as stats

"""
Logistic Growth Model
"""


def euler_step(infected_total, h, r, K):
    """
    Simulates one step of eulers method.
    New value=old value +setp size x growth rate at start of the step
        
    
    Attributes:
        infected_total (float): total population of infected at the start of the step
        h (float): step size
        r (float): growth rate
        K (float): carrying capacity
    

    Returns:
        float: C at the end of the step, h days later.
    """
    return infected_total+h * get_logistic_growth_rate(infected_total, r, K)

def rk4_step():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass

def simulate_flu_spread():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass


def get_daily_new_cases():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass


def return_summary_statistics():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass


def get_logistic_growth_rate(infected_total, r, K):
    """
        Finds the growth rate
        
    
    Attributes:
    

    Returns:
    """
    return r * infected_total * (1 - infected_total) / K



"""
Reading the Dataset
"""

def read_csv(filepath):
    """
    Reads the csv file, turning it into a list of rows, with one dict per row. The column names are the keys
        
    
    Attributes:
        filepath (str): the path of the csv file

    Returns:
        dict: A list of dictionaries
    """
    with open(filepath, 'r') as file:
        return [row for row in csv.DictReader(file)]


def get_new_cases(rows):
    """
    Retrieves the new cases per day out of the dataset.
        
    
    Attributes:
        rows (list): A list of dictionaries, each representing a row in the dataset

    Returns:
        np.array: An array of new cases each day
    """
    return np.array([float(row[ "new_cases"]) for row in rows])


def get_total_infected(new_infected, infected_pop):
    """
    Works out the total of the infected population C(t) by adding the new infected population to the previous total infected population.
        
    
    Attributes:
        new_infected (np.array): An array of new infected cases each day
        infected_pop (np.array): An array of total infected cases each day

    Returns:
        np.array: An array of total infected cases each day

    """
    return infected_pop + np.cumsum(new_infected)

def least_squares_fit():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass


def model_r():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass

def Root_mean_square_error():
    """
        
        
    
    Attributes:
    

    Returns:
    """
    pass

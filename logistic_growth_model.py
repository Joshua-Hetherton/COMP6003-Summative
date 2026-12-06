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
        r (float): growth rate per day
        K (float): carrying capacity
    

    Returns:
        float: C at the end of the step, h days later.
    """
    ## New value C=old value C + step size * dC/dT, where dC/dT is the growth rate at the start of the step
    return infected_total+h * get_logistic_growth_rate(infected_total, r, K)

def rk4_step(infected_total, h, r, K):
    """
    Simulates a step of rk4 method.
        
    
    Attributes:
        infected_total (float): total population of infected at the start of the step
        h (float): step size
        r (float): growth rate per day
        K (float): carrying capacity

    Returns:
        float: C at the end of the step, h days later.
    """
    ## k1-4 are weighted, with more weight given to k2 and k3, as they are the middle points, and hence more accurately describe the growth
    k1= get_logistic_growth_rate(infected_total, r, K)

    k2= get_logistic_growth_rate(infected_total + h*k1/2, r ,K)
    k3= get_logistic_growth_rate(infected_total + h*k2/2, r ,K)
    
    k4= get_logistic_growth_rate(infected_total + h*k3, r ,K)

    return (infected_total + h * (k1 + (2*k2) + (2*k3) + k4)/6)

def simulate_flu_spread(infected_pop, vaccine_efficency, r, base_k, days, h, method_used="euler" ):
    """
    Simulates outbreak using Euler's method, where h is one step size at a time, from day 0 to the end of asked days.
    The vaccine applied to the pop is 100% affective
        
    
    Attributes:
        infected_pop (float): Number of students who are infected at the start (C(0))
        vaccine_efficency (float): The proportion of the population that have been vaccinated before the outbreak, and is either 0, 0.2 or 0.4
        r (float): growth rate per day
        base_k (float): the population of k with nobody vaccinated
        days (int): How many days to simulate the outbreak for
        h (float): step size

    Returns:
        tuple: times and infected_total, time is an array of days, and infected is an array of C at each of those days
    """
    # The Vaccinated students
    K= base_k * (1-vaccine_efficency)
    ##The steps needed rounded, as some calcs would lose a step if not rounded
    n_steps= int(round(days/h))
    ## Allocates 1 time for each step, and +1 so 0 and the final day get included.
    times=np.linspace(0, days, n_steps+1)
    infected_total=np.zeros(n_steps+1)
    ## Setting day 0 to be 10
    infected_total[0]= infected_pop

    if method_used=="euler":
        for i in range(n_steps):
            infected_total[i+1]= euler_step(infected_total[i], h, r, K)

    elif method_used=="rk4":
        for i in range(n_steps):
            infected_total[i+1]= rk4_step(infected_total[i], h, r, K)


    return times, infected_total


def get_daily_new_cases(times, infected_total):
    """
    Works out the new cases each day. New cases on day t => C(t) - C(t-1)
        
    
    Attributes:
        times(np.array): time at each step from simulate_flu_spread
        infected_total (float): total population of infected at the start of the step
    

    Returns:
        np.array: the new cases to day t
    """
    ## Keeping only the whole days instead of the 0.1 steps. H divides by 1 day evenly
    whole_days= np.isclose( times, np.round(times))

    #Each whole day-day before is the new cases that day
    return np.diff(infected_total[whole_days])


def return_summary_statistics(time, infected_total):
    """
    Finds Peak day, Peak Number of the new cases and the total infected at end of outbreak
        
    
    Attributes:
        times(np.array): time at each step, from simulate_flu_spread function
        infected_total (float): C at each time t

    Returns:
    """
    new_cases=get_daily_new_cases(time, infected_total)
    ##+1 for 0th day
    peak_day=np.argmax(new_cases)+1

    return {"peak_day": peak_day,
            "peak_new_cases": new_cases[peak_day-1],
            "total_infected": infected_total[-1]}


def get_logistic_growth_rate(infected_total, r, K):
    """
    Finds the growth rate
        
    
    Attributes:
    

    Returns:
    """
    ## dC/dT= r * C * (1 - C/K)
    return r * infected_total * (1 - infected_total / K )

def get_exact_solution(t, infected_pop, r, K):
    """
    Works out C(t) using the analytical solution:
    C(t)=K ÷ (1+(K/C (0)-1)) × e^((-rt))
        
    
    Attributes:
        t (float): time in days
        infected_pop (float): Number of students who are infected at the start (C(0))
        r (float): growth rate per day
        k (float): carrying capacity

    Returns:
        float: C at each time t
    """
    return K / (1+( K/infected_pop -1) * np.exp(-r*np.asarray(t)))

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
    ## using DictReader to read the header rows as keys, so the columns name match exactly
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

def least_squares_fit(x, y):
    """
       figures out a straight line y=mx+c using  least squares fit to the data points (x,y)
        
    
    Attributes:
        x (np.array): An array of x values
        y (np.array): An array of y values
    

    Returns:
        typle: m and c for the equation y=mx+c
    """
    
    x = np.asarray(x)
    y = np.asarray(y)

    ## Sxx= spread out x is
    ## Sxy = How x and y are related relative to each other
    s_xx=np.sum((x - np.mean(x)) ** 2)
    s_xy=np.sum((x - np.mean(x)) * (y - y.mean()))
    m= s_xy / s_xx

    return m, y.mean() - m * x.mean()



def model_r(infected_total, time):
    """
    Estimates the growth rate of r from the data.
    In the dataset, C grows as C0 * e^(rt) in the early stages of the outbreak, so the log can be taken of C= a+r * t, where its slope will be r.
        
    
    Attributes:
        infected_total (np.array): An array of total infected cases each day

    Returns:
    """
    days= np.arange(1, time+1)
    return least_squares_fit(days, np.log(infected_total[:time]))

def root_mean_square_error(observed, predicted):
    """
    Works out RMSE, which is the observed gap between the predicted and actual values.
    The lower the RMSE, the better the model fitted the data.
        
    
    Attributes:
        observed (np.array): An arrya of the real values from the dataset
        predicted (np.array): An array of the predicted values from the same days
    Returns:
        float: RMSE
    """
    return np.sqrt(np.mean((np.asarray(observed) - np.asarray(predicted)) ** 2))

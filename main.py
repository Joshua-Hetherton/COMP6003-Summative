import scipy.stats as stats
import numpy as np

from logistic_growth_model import get_total_infected, get_new_cases, read_csv


"""


"""

def plot_growth_rate():
    """
    
    

    Attributes:
    

    Returns:
    """
    pass

def check_step_size():
    """
    
    

    Attributes:
    

    Returns:
    """
    pass

def vaccine_efficency_analysis():
    """
    
    

    Attributes:
    

    Returns:
    """
    pass

def r_sensitivity_analysis():
    """
    
    

    Attributes:
    

    Returns:
    """
    pass


if __name__ == "__main__":
    ##Intial Starting Parameters
    infected_pop=10
    new_cases=get_new_cases(read_csv("dataset_A_flu.csv"))
    infected_tot=get_total_infected(new_cases, infected_pop)

    print("Total Infected Population: ", infected_tot)
    print("New Cases: ", new_cases)


    pass
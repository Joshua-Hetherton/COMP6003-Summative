import numpy as np
import matplotlib.pyplot as plt



"""
All charts that are to be displayed.
"""

def plot_dataset(infected_total, times, simulated_total, training_days, path):
    """
    Plots the dataset against the model, with the days that are used to find r (1-7) differently from the test days of 8-10
    

    Attributes:
        infected_total (np.array): the total infected population at each time step
        times (np.array): the time at each step, from simulate_flu_spread function
        simulated_total (np.array): C at each time t
        training_days (int): the number of days used to find r
        path (str): file name to save chart to
    """
    days=np.arange(1, len(infected_total)+1)
    ## Use first 10  days of model, disgarding all 120 as it would be too long to display properly
    first_days= times <= len(infected_total)

    plt.plot(times[first_days], simulated_total[first_days], "o", label="Model Dataset")
    plt.scatter(days[:training_days], infected_total[:training_days], color="red", label="Dataset used to find r")
    plt.scatter(days[training_days:], infected_total[training_days:], color="blue", label="Testing r")
    ## Axis
    plt.xlabel("Days")
    plt.ylabel("Total Infected Population (C)")
    plt.title("Model Against the Dataset")
    plt.legend()
    plt.savefig(path)
    plt.close()


def plot_vaccine_efficency(results, path):
    """
    Plots the total infected and the new cases per day for each % of population vaccinated.
    

    Attributes:
        results (list): Ouput of vaccine_efficency_sensitivity_analysis function
        path (str): file name to save chart to
    """
    plt.figure(figsize=(10,4))
    for result in results:
        label=f"{result['vaccine_efficency']*100}% Vaccinated"
        plt.subplot(1,2,1)
        plt.plot(result["times"], result["infected_total"], label=label)
        plt.subplot(1,2,2)
        # Start at day 1
        plt.plot(np.arange(1, len(result["new_cases"])+1),result["new_cases"], label=label)
    plt.subplot(1,2,1)
    plt.xlabel("Days")
    plt.ylabel("Total Infected Population (C)")
    plt.title("Total Infected Population (C) over Time")
    plt.legend()

    plt.subplot(1,2,2)
    plt.xlabel("Days")
    plt.ylabel("New Cases per Day")
    plt.title( "New Cases per day")

    plt.savefig(path)
    plt.close()



def plot_step_size(step_sizes, errors, path):
    """
    Displays largest difference between the exact formula with the step size, for Eulers & RK4
    

    Attributes:
        step_sizes (list): list of step sizes to check
        errors (dict): output of check_step_size function, eulers and rk4 errors
        path (str): file name to save chart to
    """
    ## Changes the scale of x and y axis to use a log scale, to magnify the differences
    plt.loglog(step_sizes, errors["euler"], label="Euler")
    plt.loglog(step_sizes, errors["rk4"], label="RK4")
    plt.xlabel("Step Size (h)")
    plt.ylabel("Largest Difference Error")
    plt.title("Euler and Rk4 error against the step size")
    plt.legend()
    plt.savefig(path)
    plt.close()


def plot_r_sensitivity_analysis(results, path):
    """
    Plots peak day and new cases as r changes
    

    Attributes:
        results(list): r_sensitivity_analysis output
        path(str): file name to save chart to
    """
    r_values=[ result["r"] for result in results]
    peak_days=[result["summary_stats"]["peak_day"] for result in results]
    peak_new_cases=[result["summary_stats"]["peak_new_cases"] for result in results]

    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.plot(r_values, peak_days)
    plt.xlabel("Growth Rate (r)")
    plt.ylabel("Peak Day")
    plt.title("Peak Day against the Growth Rate (r)")

    plt.subplot(1,2,2)
    plt.plot(r_values, peak_new_cases)
    plt.xlabel("Growth Rate (r)")
    plt.ylabel("Peak New Cases")
    plt.title("Peak New cases against the Growth Rate (r)")

    plt.legend()
    plt.savefig(path)
    plt.close()




import scipy.stats as stats
import numpy as np

from logistic_growth_model import (get_total_infected, get_new_cases, read_csv, get_logistic_growth_rate, euler_step, model_r,
                                   simulate_flu_spread, get_daily_new_cases, get_exact_solution, root_mean_square_error,return_summary_statistics)

from plotting import (plot_dataset, plot_vaccine_efficency, plot_step_size, plot_r_sensitivity_analysis)
"""


"""

def check_step_size(infected_pop, r, k, step_sizes, days=120):
    """
    Checks Euler and RK4 against the exact solution via the analytical solution of the model, when no one is vaccinated
    

    Attributes:
        infected_pop (float): Number of students who are infected at the start (C(0))
        r (float): growth rate per day
        k (float): carrying capacity
        step_sizes (list): list of step sizes to check
        days (int): number of days to simulate
    

    Returns:
        dict: The largest difference from the exact solution for each step size and method used
    """
    error_dict= {"euler": [], "rk4":[]}

    for h in step_sizes:
        for method_used in error_dict:
            times, simulated_total= simulate_flu_spread(infected_pop, 0, r, k, days, h, method_used)
            exact_total= get_exact_solution(times, infected_pop, r, k)

            ## Calcultating error between exact solution using the largest step, so its clearly visible
            error_dict[method_used].append(np.max(np.abs(simulated_total- exact_total)))

    return error_dict
    
    
def vaccine_efficency_analysis(infected_pop, r, k, efficency_list, method_used, h=0.1, days=120):
    """
    Running each outbreak for each vaccine efficency, finding peak day, peak new casesm and total infected
    

    Attributes:
        infected_pop (float): Number of students who are infected at the start (C(0))
        r (float): growth rate per day
        k (float): carrying capacity
        efficency_list (list): the proportion of populaton vaccinated (0, 0.2, 0.4)
        method_used (str): the method used to simulate the outbreak (euler or rk4)
        h (float): step size
        days (int): number of days to simulate

    Returns:
    """

    results=[]
    for vaccine_efficency in efficency_list:
        times, simulated_total=simulate_flu_spread(infected_pop, vaccine_efficency, r, k, days, h,method_used)
        results.append({
            "vaccine_efficency": vaccine_efficency,
            "K": k*(1-vaccine_efficency),
            "times": times,
            "infected_total": simulated_total,
            "new_cases": get_daily_new_cases(times, simulated_total),
            "summary_stats": return_summary_statistics(times, simulated_total)
        })
    return results


def r_sensitivity_analysis(infected_pop, r, k, factors, method_used, h=0.1, days=120):
    """
    Checks how results differ when r is a bit higher/lower than the fitted value
    

    Attributes:
        infected_pop (float): Number of students who are infected at the start (C(0))
        r (float): growth rate per day
        k (float): carrying capacity
        factors (tuple): The factor we use to multiply r by, to see sensitivity of r
        method_used (str): the method used to simulate the outbreak (euler or rk4)
        h (float): step size
        days (int): number of days to simulate

    Returns:
        list: One dict for each factor, with the results of the simulation
    """
    results=[]

    for factor in factors:
        new_r= r*factor
        times, simulated_total=simulate_flu_spread(infected_pop, 0, new_r, k, days, h, method_used)
        results.append({ "factor": factor, "r": new_r, "summary_stats":return_summary_statistics(times, simulated_total)})

    return results


if __name__ == "__main__":
    ##Intial Starting Parameters
    infected_pop=10
    k=6000
    time=7

    new_cases = get_new_cases(read_csv("dataset_A_flu.csv"))
    infected_total = get_total_infected(new_cases, infected_pop)
    print(f"""Total Infected: {infected_total}
New Cases: {new_cases} """)

    ##Find r from days 1-7, with days 8-10 for testing error
    r, intercept= model_r(infected_total, time)
    check_r_value= stats.linregress(np.arange(1, time+1), np.log(infected_total[:time]))
    print("""##------ Finding r with Days 1-7""")
    print(f"""
    Model r: {r}
    Checking r:
    - Slope from linear regress: {check_r_value.slope}
    - Standard Error: {check_r_value.stderr}
    ##------------------------------------##
    Checking the model by doing one step:

    C =10 => dC/dt= {get_logistic_growth_rate(infected_pop, r, k)}
    C after Eueler Step of 0.1 day: {euler_step(infected_pop, 0.1, r, k)}
    """)

    ##Simulating the 120 days with vaccine efficiency of 0%, 20% and 40%
    for method_used in ["euler", "rk4"]:
        print(f"##------ {method_used} ------##")
        for result in vaccine_efficency_analysis(infected_pop, r, k , [0, 0.2, 0.4], method_used):
            summary=result["summary_stats"]
            print(f"""
            Vaccinated: {result["vaccine_efficency"]*100}%
            K: {result["K"]}
            Peak Day: {summary["peak_day"]}
            Peak New Cases: {summary["peak_new_cases"]:.1f}
            Total Infected: {summary["total_infected"]:.1f}
            """)

    ##Comparing Euler against RK4 with 0% Vaccination, with a small, and large step size
    times, euler_total= simulate_flu_spread(infected_pop, 0, r, k, 120, 0.1, "euler")
    times, rk4_total= simulate_flu_spread(infected_pop, 0, r, k, 120, 0.1, "rk4")
    exact_total=get_exact_solution(times, infected_pop, r, k)

    vaccine_results= vaccine_efficency_analysis(infected_pop, r, k, [0, 0.2, 0.4], "rk4")
    plot_vaccine_efficency(vaccine_results, "./Plots/vaccine_efficency.png")

    ##Displaying the differences between each
    print("""##------ Displaying Euler vs RK4 with 0% Vaccination""")
    print(f"""
    C on day 10:
    Exact Formula: {exact_total[np.isclose(times, 10)][0]}
    Euler: {euler_total[np.isclose(times, 10)][0]}
    RK4: {rk4_total[np.isclose(times, 10)][0]}
    """)

    peak_day= np.log(k/infected_pop - 1)/r
    print(f"""
    C on day {peak_day:.2f}:
    K/2: {k/2}
    {get_exact_solution(peak_day, infected_pop, r, k)}
    """)


    ## R sensitivity analysis
    ## No vaccinateion
    print("##------ R sensitivity Analysis ------##")
    sensitivity_results= r_sensitivity_analysis(infected_pop, r, k, [0.8, 0.9, 1, 1.1, 1.2], "rk4")
    for result in sensitivity_results:
        summary=result["summary_stats"]
        ## result["factor"]-1:.% to display percentage change from model r value
        print(f"""
        r={result["r"]:.3f} with factor {result["factor"]-1:.0%}
        Peak Day: {summary["peak_day"]}
        Peak New Cases: {summary["peak_new_cases"]:.1f}
        Total Infected: {summary["total_infected"]:.1f}
        """)
    plot_r_sensitivity_analysis(sensitivity_results, "./Plots/r_sensitivity_analysis.png")


    ## Display largest difference of step size over the 120days, for different step sizes
    print("##------ Step Size Analysis ------##")
    step_sizes=[1, 0.5, 0.1, 0.01]
    errors_dict=check_step_size(infected_pop, r,k, step_sizes)

    for i,h in enumerate(step_sizes):
        print(f""" 
        h={h}
        Euler: {errors_dict["euler"][i]}
        Rk4: {errors_dict["rk4"][i]}
        """)

    plot_step_size(step_sizes, errors_dict, "./Plots/step_size_error.png")


    ## Displaying RMSE
    ##Predicitng days 1-10 with fitted r, and no vaccination.
    times, predicted_total=simulate_flu_spread(infected_pop, 0, r, k, 120, 0.1, "rk4")

    plot_dataset(infected_total, times, predicted_total, time, "./Plots/dataset_fit.png" )

    ## Uses [1:!1] to skip day 0, using days 1-10, the same as the dataset
    predicted_cases=predicted_total[np.isclose(times, np.round(times))][1:11]

    predicted_new= get_daily_new_cases(times, predicted_total)[:10]
    print("""##------ RMSE Analysis ------##""")
    print(f"""
    Days 8-10:
    Observed Cases: {infected_total[time:]}
    Predicted Cases: {predicted_cases[time:].round(1)}
    Observed New Cases {new_cases[time:]}
    Predicted New Cases: {predicted_new[time:].round(1)}
    ##--##
    RMSE of Cases on days 1-7, finding r: {root_mean_square_error(infected_total[:time], predicted_cases[:time])}
    RMSE of Cases on days 8-10, testing the model: {root_mean_square_error(infected_total[time:], predicted_cases[time:])}
    RMSE of New cases on days 8-10, testing the model: {root_mean_square_error(new_cases[time:], predicted_new[time:])}
    """)

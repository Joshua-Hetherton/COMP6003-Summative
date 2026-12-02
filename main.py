import scipy.stats as stats
import numpy as np

from logistic_growth_model import (get_total_infected, get_new_cases, read_csv, get_logistic_growth_rate, euler_step, model_r,
                                   simulate_flu_spread, get_daily_new_cases)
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
    k=6000
    time=7

    new_cases = get_new_cases(read_csv("dataset_A_flu.csv"))
    infected_total = get_total_infected(new_cases, infected_pop)
    print(f"""Total Infected: {infected_total}
New Cases: {new_cases} """)

    ##Find r from days 1-7, with days 8-10 for testing error
    r, intercept= model_r(infected_total, time)
    check_r_value= stats.linregress(np.arange(1, time+1), np.log(infected_total[:time]))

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
    for vaccine_efficency in (0, 0.2, 0.4):
        times, simulated_total= simulate_flu_spread(infected_pop, vaccine_efficency, r, k, 120, 0.1)
        simulated_new_cases= get_daily_new_cases(times, simulated_total)
        print(f"""
        Vaccine Efficency: {vaccine_efficency*100}%:
        K: {k*(1-vaccine_efficency)}
        C on day 10: {simulated_total[np.isclose(times, 10)][0]}
        C on Day 120: {simulated_total[-1]}
        New Cases Days 1-5: {simulated_new_cases[:5].round(2)}
        """)

    ##Comparing Euler against RK4 with 0% Vaccination, with a small, and large step size
    print("Euler Against RK4, where C=20")
    for method_used in ("euler", "rk4"):
        for h in (0.1, 1):
            times, simulated_total = simulate_flu_spread(infected_pop, 0, r, k, 120, h, method_used)
            print(f"""
            Method Used: {method_used}
            Step Size: {h}
            C on Day 20: {simulated_total[np.isclose(times, 20)][0]}

            """)

    pass
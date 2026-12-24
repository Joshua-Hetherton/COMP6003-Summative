import unittest
import numpy as np

import logistic_growth_model as lgm


"""
Unit Tests
"""

class TestModel(unittest.TestCase):
    """

    """

    def test_euler_step_hand_formula(self):
        """
        Checks the Euler step against the hand-calculated formula for a single step.

        Equation:
            new C = C + h * r *C * (1 - C/K)
            Essentialy the old C plus step sizes times the slope of dC/dt=r×C×(1-C/K)

        Variables:
            C: Pre-infected students
            h=0.1 Step size in days
            r = 0.2 Growth rate per day
            K = 6000 Susceptible stundents (Can be infected)
        """

        self.assertAlmostEqual(lgm.euler_step(10, 0.1, 0.2, 6000), 10.199667, places=5)

    def test_rl4_matches_exact_solution(self):
        """
        RK4 simulation is checked against the exact formula for the entirety of the 120days.

        Equation:
            C(t)=K÷(1+(K/C(0) -1))×e^((-rt))

        Variables:
            C(0)=10: the students infected at the start of the simulation
            r=0.2212: Growth rate per day
            K=6000: students susceptible to the infection, assuming no vaccinations
            t : time in days, from 0-120
        """

        times, simulated_total= lgm.simulate_flu_spread(10, 0, 0.2212, 6000, 120, 0.1, "rk4")
        exact_total= lgm.get_exact_solution(times, 10, 0.2212, 6000)

        self.assertLess(np.max( np.abs(simulated_total-exact_total)), 0.001)

    def test_vaccination_ceiling(self):
        """
        To test whether vaccination lowers K, while C levels rise and eventually plateau without exceeding k.

        Equation:
            K=6000 * (1-vaccine_efficency)

        Variables:
            K=4800 : The students susceptible to the infection, assuming 20% of the population is vaccinated
            C : The total student infected, over 120 days with rk4
            vaccine_efficency=0.2 : 20% of the population is vaccinated
        """

        times, simulated_total=lgm.simulate_flu_spread(10, 0.2, 0.2212, 6000, 120, 0.1, "rk4")
        self.assertAlmostEqual(simulated_total[-1], 4800, delta=1)
        self.assertLessEqual(simulated_total.max(), 4800)


class TestFitting(unittest.TestCase):
    """

    """
    def test_least_squares(self):
        """
        Testing least squares line by hand-calculated values

        Equations:
            m= Sxy / Sxx : Gradient of the line (slope)
            c = y_mean - m * x_mean : Intercept of the line
            Sxx = sume of (x-x_mean)^2 : How spread out the x values are
            Sxy = sum of (x-x_mean)(y-y_mean) : How spread out the x and y values are
        Variables:
            x = [1, 2, 3] : example day numbers
            y = [2, 4, 5] : example of fitted values
            x_mean = 2 : mean of x values
            y_mean = 3.667 : mean of y values
        """
        m, c = lgm.least_squares_fit([1, 2, 3], [2, 4, 5])
        self.assertAlmostEqual(m, 1.5)
        self.assertAlmostEqual(c, 2/3)


    def test_rmse(self):
        """
        Checking RMSE using week-5 example values
        Equation:
            RMSE= sqrt( 1/n *sum(observed - predicited)^2 )

        Variables:
            observed = 45, 50, 62, 70 : real values
            predicted = 46, 48, 60, 74 : predicted values that the model calculated
            n=4 : number of points
        """
        self.assertAlmostEqual(lgm.root_mean_square_error([45, 50, 62, 70], [46,48, 60,74]), 2.5)



## RUn python -m unittest -v
if __name__ == '__main__':
    unittest.main()
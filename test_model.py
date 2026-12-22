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
        """


class TestFitting(unittest.TestCase):
    """

    """
    def test_least_squares(self):
        """
        """

    def test_rmse(self):
        """
        """


if __name__ == '__main__':
    unittest.main()
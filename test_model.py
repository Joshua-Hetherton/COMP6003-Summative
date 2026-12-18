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
        """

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
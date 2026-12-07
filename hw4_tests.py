import unittest
import hw4
from hw3_tests import reduced_data

BACH = "Education.Bachelor's Degree or Higher"
HISP = "Ethnicities.Hispanic or Latino"
POV = "Income.Persons Below Poverty Level"

class TestParseLine(unittest.TestCase):
    def test_blank_line(self):
        self.assertEqual(hw4.parse_line("   "), None)


    def test_filter_gt_converts_number(self):
        self.assertEqual(hw4.parse_line(f"filter-gt:{BACH} : 60."), ("filter-gt", [BACH, 60.0]))

    def test_unknown_operation(self):
        with self.assertRaises(hw4.OperationError):
            hw4.parse_line("stuff")

    def test_invalid_number(self):
        with self.assertRaises(hw4.OperationError):
            hw4.parse_line(f"filter-lt:{HISP}:abc")

class TestSpitField(unittest.TestCase):
    def test_education_field(self):
        self.assertEqual(hw4.split_field(BACH), ("Education", "Bachelor's Degree or Higher"))

    def test_only_first_dot_splits(self):
        self.assertEqual(hw4.split_field("Income.A,B"), ("Income", "A,B"))

    def test_greater_than_is_strict(self):
        self.assertEqual(hw4.filter_by_field(reduced_data, BACH, 31.5, True), [reduced_data[3]])

    def test_less_than_ethnicity(self):
        self.assertEqual(hw4.filter_by_field(reduced_data, HISP, 5, False), [reduced_data[0], reduced_data[6]])


class TestEstimatePopulation(unittest.TestCase):
    def test_education_single_county(self):
        self.assertAlmostEqual(hw4.estimate_population([reduced_data[2]], BACH), 87911.145)

    def test_empty_list(self):
        self.assertEqual(hw4.estimate_population([], HISP), 0)

class TestPercentOfPopulation(unittest.TestCase):
    def test_single_county(self):
        self.assertAlmostEqual(hw4.percent_of_population([reduced_data[2]], POV), 14.3)

    def test_zero_population_raises(self):
        with self.assertRaises(hw4.OperationError):
            hw4.percent_of_population([], POV)

if __name__ == "__main__":
    unittest.main()


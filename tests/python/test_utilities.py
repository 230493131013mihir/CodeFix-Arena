import unittest

from python.calculator.calculator import divide
from python.student.student_result import average
from python.attendance.attendance import attendance_percentage
from python.employee.salary import net_salary
from python.inventory.stock import can_fulfil_order


class UtilityTests(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)

    def test_average(self):
        self.assertAlmostEqual(average([80, 90, 70]), 80)

    def test_attendance_percentage(self):
        self.assertAlmostEqual(attendance_percentage(18, 20), 90)

    def test_net_salary(self):
        self.assertEqual(net_salary(30000, 2500), 27500)

    def test_inventory_sufficient_stock(self):
        self.assertTrue(can_fulfil_order(20, 5))

    def test_inventory_insufficient_stock(self):
        self.assertFalse(can_fulfil_order(3, 5))


if __name__ == "__main__":
    unittest.main()

import unittest
from pid import PID

class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(kp=2).update(10, 0), 20)

    def test_integral(self):
        pid = PID(kp=0, ki=1, dt=0.1)
        pid.update(10, 0)
        self.assertAlmostEqual(pid.update(10, 0), 2)

    def test_batas_keluaran(self):
        self.assertEqual(PID(kp=100).update(10, 0), 100)
        self.assertEqual(PID(kp=100).update(-10, 0), -100)

    def test_anti_windup(self):
        pid = PID(kp=0, ki=1, dt=0.1, limit=5)
        pid.update(100, 0)
        self.assertEqual(pid.integral, 0)

if __name__ == "__main__":
    unittest.main()

# test_app.py - 单元测试

import unittest
from app import add, subtract, multiply, divide, power

class TestCalculator(unittest.TestCase):
    """计算器测试类"""
    
    def test_add(self):
        """测试加法"""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(100, 200), 300)
    
    def test_subtract(self):
        """测试减法"""
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 5), -5)
        self.assertEqual(subtract(10, 10), 0)
    
    def test_multiply(self):
        """测试乘法"""
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(0, 5), 0)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(10, 10), 100)
    
    def test_divide(self):
        """测试除法"""
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(9, 3), 3)
        self.assertEqual(divide(100, 4), 25)
    
    def test_divide_by_zero(self):
        """测试除以0的异常"""
        with self.assertRaises(ValueError):
            divide(10, 0)
    
    def test_power(self):
        """测试幂运算"""
        self.assertEqual(power(2, 3), 8)
        self.assertEqual(power(5, 2), 25)
        self.assertEqual(power(10, 0), 1)

if __name__ == '__main__':
    print("开始运行单元测试...")
    print("=" * 40)
    unittest.main(verbosity=2)


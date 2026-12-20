# test_peatblock.py
"""
Tests for peatblock module.
"""

import unittest
from peatblock import peatblock

class Testpeatblock(unittest.TestCase):
    """Test cases for peatblock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = peatblock()
        self.assertIsInstance(instance, peatblock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = peatblock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

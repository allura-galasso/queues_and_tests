import unittest 
from process import Process

class Testprocess(unittest.TestCase):
    """Unit tests for the Process class"""

    def test_init_name(self):
        """Test initialization with just a name"""
        p1_nameonly = Process('fillername')

        # Default cycles value should be 100
        self.assertEqual(p1_nameonly.cycles, 100)

        #link and prev are default to None
        self.assertIsNone(p1_nameonly.link)
        self.assertIsNone(p1_nameonly.prev)

    def test_init_name_and_cycles(self):
        """Test initialization with a name and a specified number of cycles"""
        p_cycle = Process('filname', 250)

        # Check if cycles are set correctly
        self.assertEqual(p_cycle.cycles, 250)

        # link and prev are default to None
        self.assertIsNone(p_cycle.link)
        self.assertIsNone(p_cycle.prev)

    def test_eq(self):
        """Test equality and inequality of Process objects"""
        p1 = Process('P_equal')
        p2 = Process('P_equal')
        
        # Processes with same cycles value (default) should be equal
        self.assertEqual(p1.cycles, p2.cycles)

        p3 = Process('P_notequal', 500)
        
        # Processes with different cycle values should not be equal
        self.assertNotEqual(p1.cycles, p3.cycles)

    def test_repr(self):
        """Test the string representation of the Process object"""
        p_print = Process('Printtest')
        print(p_print)

if __name__ == '__main__':
    unittest.main()

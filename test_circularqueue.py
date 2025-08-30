import unittest
from circularqueue import CircularQueue
from process import Process

class TestCircularQueue(unittest.TestCase):
    """Unit tests for the CircularQueue class"""

    def test_init_empty(self):
        """Test initialization with no processes"""
        cq = CircularQueue()

        self.assertEqual(cq._len, 0)
        self.assertEqual(cq._head, None)
        self.assertEqual(cq._d_processes, dict())
        
        self.assertEqual(repr(cq), 'CircularQueue()')

    def assertNodeEqual(self, node, expected, expected_prev, expected_link):
        """Helper method to check node equality. """
        self.assertEqual(node, expected)
        self.assertEqual(node.prev, expected_prev)
        self.assertEqual(node.link, expected_link)

    def test_init_with_processes(self):
        """Test initialization with a list of processes"""
        p1 = Process('squidward')
        p2 = Process('patrick')
        p3 = Process('Spongebob')
        cq = CircularQueue([p1, p2, p3])

        self.assertEqual(cq._len, 3)
        self.assertEqual(cq._head, p1)

        self.assertEqual(repr(cq), f'CircularQueue({p1}, {p2}, {p3})')

    def test_add_process_one(self):
        """Test adding a single process"""
        p1 = Process('Sandy')
        cq = CircularQueue()

        cq.add_process(p1)

        self.assertEqual(len(cq._d_processes), 1)
        self.assertEqual(cq._len, 1)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p1, p1)
        
    def test_add_process_two(self):
        """Test adding two processes at a time"""
        p1 = Process('Gary', 50)
        p2 = Process('Bikini Bottom', 2000)
        cq = CircularQueue()

        cq.add_process([p1, p2])

        self.assertEqual(len(cq._d_processes), 2)
        self.assertEqual(cq._len, 2)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p2, p2)
        self.assertNodeEqual(p2, p2, p1, p1)

    def test_add_process_three(self):
        """Test adding three processes at a time"""
        p1 = Process('Incredible')
        p2 = Process('Incredulus')
        p3 = Process('Superb')
        cq = CircularQueue()

        cq.add_process([p1, p2, p3])

        self.assertEqual(cq._len, 3)
        self.assertEqual(len(cq._d_processes), 3)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p3, p2)
        self.assertNodeEqual(p2, p2, p1, p3)
        self.assertNodeEqual(p3, p3, p2, p1)

    def test_repr(self):
        """Test string representation of the circular queue"""
        p1 = Process('Incredible')
        p2 = Process('Incredulus')
        p3 = Process('Superb')

        cq = CircularQueue()

        cq.add_process([p1, p2, p3])
        self.assertEqual(repr(cq), f'CircularQueue({p1}, {p2}, {p3})')

    def test_remove_process_3_middle(self):
        """Test removing three processes from the middle"""
        p1 = Process('Lovely')
        p2 = Process('Valentine')
        p3 = Process('Beautiful')
        p4 = Process('Talented')
        p5 = Process('Wonderful')
        p6 = Process('Excellent')

        cq = CircularQueue([p1, p2, p3, p4, p5, p6])

        cq.remove_process([p2, p3, p4])

        self.assertEqual(cq._len, 3)
        self.assertEqual(len(cq._d_processes), 3)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p6, p5)
        self.assertNodeEqual(p5, p5, p1, p6)
        self.assertNodeEqual(p6, p6, p5, p1)

    def test_remove_process_3_head(self):
        """Test removing the first three processes"""
        p1 = Process('Lovely')
        p2 = Process('Valentine')
        p3 = Process('Beautiful')
        p4 = Process('Talented')
        p5 = Process('Wonderful')
        p6 = Process('Excellent')

        cq = CircularQueue([p1, p2, p3, p4, p5, p6])
        cq.remove_process([p1, p2, p3])

        self.assertEqual(cq._len, 3)
        self.assertEqual(len(cq._d_processes), 3)
        self.assertEqual(cq._head, p4)

        self.assertNodeEqual(p4, p4, p6, p5)
        self.assertNodeEqual(p5, p5, p4, p6)
        self.assertNodeEqual(p6, p6, p5, p4)

    def test_remove_process_3_final(self):
        """Test removing the last three processes"""
        p1 = Process('Lovely')
        p2 = Process('Valentine')
        p3 = Process('Beautiful')
        p4 = Process('Talented')
        p5 = Process('Wonderful')
        p6 = Process('Excellent')

        cq = CircularQueue([p1, p2, p3, p4, p5, p6])

        cq.remove_process([p4, p5, p6])

        self.assertEqual(cq._len, 3)
        self.assertEqual(len(cq._d_processes), 3)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p3, p2)
        self.assertNodeEqual(p3, p3, p2, p1)
        self.assertNodeEqual(p2, p2, p1, p3)

    def test_remove_process_1(self):
        """Test removing a single process"""
        p1 = Process('Lovely')
        p2 = Process('Valentine')
        p3 = Process('Beautiful')
        p4 = Process('Talented')
        p5 = Process('Wonderful')
        p6 = Process('Excellent')

        cq = CircularQueue([p1, p2, p3, p4, p5, p6])

        cq.remove_process(p4)

        self.assertEqual(cq._len, 5)
        self.assertEqual(len(cq._d_processes), 5)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p6, p2)
        self.assertNodeEqual(p2, p2, p1, p3)
        self.assertNodeEqual(p3, p3, p2, p5)
        self.assertNodeEqual(p5, p5, p3, p6)
        self.assertNodeEqual(p6, p6, p5, p1)

    def test_kill_3_middle(self):
        """Test removing three processes from the middle based on pids"""
        p1 = Process('Lovely')
        p2 = Process('Valentine')
        p3 = Process('Beautiful')
        p4 = Process('Talented')
        p5 = Process('Wonderful')
        p6 = Process('Excellent')

        cq = CircularQueue([p1, p2, p3, p4, p5, p6])

        cq.kill([p3.pid, p4.pid, p5.pid])

        self.assertEqual(len(cq._d_processes), 3)
        self.assertEqual(cq._len, 3)
        self.assertEqual(cq._head, p1)

        self.assertNodeEqual(p1, p1, p6, p2)
        self.assertNodeEqual(p2, p2, p1, p6)
        self.assertNodeEqual(p6, p6, p2, p1)

if __name__ == '__main__':
    unittest.main()

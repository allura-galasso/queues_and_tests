class Process:
    """A class to represent a process in a circular queue."""
    
    def __init__(self, pid: str, cycles=100):
        """Initialize process with pid and cycles."""
        self.pid = pid
        self.cycles = cycles
        self.link = None
        self.prev = None

    def __eq__(self, other):
        """Check equality based on pid."""
        return self.pid == other.pid
    
    def __repr__(self):
        """Return string representation of process."""
        return f'Process({self.pid}, {self.cycles})'

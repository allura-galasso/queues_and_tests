from process import Process

class CircularQueue:
    """A circular queue to allow us to run processes turn-by-turn"""
    def __init__(self, processess = None):
        self._len = 0
        self._head = None
        self._d_processes = dict()
        if processess is not None:
            self.add_process(processess)
    
    def __len__(self):
        """Returns the number of processes in the queue"""
        return self._len
    
    def __repr__(self):
        """Returns a string representation of the circular queue"""
        if self._head is None:
            return (f'CircularQueue()')
        else:
            return_string = []

            curr = self._head
            for i in range(self._len):
                return_string.append(f"Process({curr.pid}, {curr.cycles})")
                curr = curr.link

            return f"CircularQueue({', '.join(return_string)})"
            
        
    
    def add_process(self, process: Process):
        """Adds one or more processes to the end of the circular queue"""
        if type(process) is not list:
            process = [process]
        for p in process:

            self._d_processes[p.pid] = p
            self._len += 1

            if self._head is None:
                self._head = p
                self._head.link = self._head.prev = self._head
    
            elif self._len == 1:
                self._head.link = self._head.prev = p
                p.prev = p.link = self._head

            else:
                p.link = self._head
                p.prev = self._head.prev

                self._head.prev.link = p
                self._head.prev = p
    
    def kill(self, pids: Process):
        """remove a process based on a pid or multiple pids"""
        if type(pids) is not list:
            pids = [pids]

        for pid in pids:
            self.remove_process(self._d_processes[pid])

    
    def remove_process(self, processes: Process):
        """Removes a process from the circular queue"""
        if type(processes) is not list:
            processes = [processes]

        for p in processes:
            self._len -= 1

            if p.pid in self._d_processes.keys():
                self._d_processes.pop(p.pid)
                
            if self._head is None:
                raise RuntimeError('CiricularQueue Is Empty')
            
            if self._head == p:
                if self._len == 0:
                    self._d_processes = {}
                    self._head = None
                else:
                    self._head = self._head.link
            
            p.prev.link = p.link
            p.link.prev = p.prev




    def run(self, n_cycles):
        """Runs circular queue for n_cycles, giving each process 1 cycle at a time"""
        n_remaining = n_cycles
        return_strings = []   # Using an intermediate list since appending to a string is O(n)

        
        while n_remaining:
            self._head.cycles -= 1

            if self._head.cycles == 0:
                return_strings.append(f"{self._head.pid} finished after {n_cycles-n_remaining+1} computational cycles.")
                self.remove_process(self._head)

            else:
                self._head = self._head.link
            
            n_remaining -= 1

        return '\n'.join(return_strings)
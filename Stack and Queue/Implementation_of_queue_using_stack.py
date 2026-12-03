class Queue:
    def __init__(self):
        self.st1 = []
        self.st2 = []
    def enqueue(self, val):
        while self.st1:
            self.st2.append(self.st1.pop())
        self.st1.append(val)
        while self.st2:
            self.st1.append(self.st2.pop())
    def dequeue(self):
        if not self.st1:
            return "Oops! queue is empty"
        e = self.st1.pop()
        return e
    def is_empty(self):
        return len(self.st1) == 0
    def peek(self):
        return self.st1[-1]
    def size(self):
        return len(self.st1)
    
q = Queue()
q.enqueue(100)
q.enqueue(200)
q.enqueue(300)
q.enqueue(400)

print(q.st1)

q.dequeue()

print(q.st1)

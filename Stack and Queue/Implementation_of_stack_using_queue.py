from collections import deque
class StackUsingQueue:
    def __init__(self):
        self.queue = deque()
    def push(self, val):
        self.queue.append(val)
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())
    def pop(self):
        if not self.queue:
            return "Oops! stack is empty"
        return self.queue.popleft()
    def peek(self):
        if not self.queue:
            return "Oops! stack is empty"
        return self.queue[0]
    def is_empty(self):
        return len(self.queue) == 0
    def bottom(self):
        if not self.queue:
            return "Oops! stack is empty"
        return self.queue[-1]
    def size(self):
        return len(self.queue)
        
        
s = StackUsingQueue()
s.push(100)
s.push(200)
s.push(300)
s.push(400)

print(s.queue)

s.pop()

print(s.queue)
print(s.is_empty())
print(s.peek())
print(s.bottom())
print(s.size())
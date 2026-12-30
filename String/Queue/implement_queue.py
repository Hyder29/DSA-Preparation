
class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x):
        self.stack1.append(x)

    def transfer(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

    def pop(self):
        self.transfer()
        return self.stack2.pop()

    def peek(self):
        self.transfer()
        return self.stack2[-1]

    def empty(self):
        return not self.stack1 and not self.stack2


# Test cases
queue = MyQueue()

queue.push(10)
queue.push(20)
queue.push(30)

print(queue.peek())   # 10
print(queue.pop())    # 10
print(queue.pop())    # 20
print(queue.empty())  # False
print(queue.pop())    # 30
print(queue.empty())  # True

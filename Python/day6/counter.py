class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        self.value += 1
    def decrement(self):
        self.value -= 1
    def display(self):
        print("Counter Value:", self.value)
c = Counter()
c.increment()
c.increment()
c.decrement()
c.display()
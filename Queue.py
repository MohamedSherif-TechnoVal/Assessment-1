class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
    
    def dequeue(self):
        if self.is_empty():
            return "queue is empty"
        return self.items.pop(0)
    
    def front(self):
        if self.is_empty():
            return "queue is empty"
        return self.items[0]
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)


q = Queue()
q.enqueue("person1")
q.enqueue("person2")
q.enqueue("person3")
print(q.front())
print(q.dequeue())
print(q.dequeue())
print(q.size())
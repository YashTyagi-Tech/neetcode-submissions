class MyQueue:

    def __init__(self):
        self.buf1=[]
        self.buf2=[]
        

    def push(self, x: int) -> None:
        self.buf1.append(x)
        

    def pop(self) -> int:
        if not self.buf2:
            while self.buf1:
                self.buf2.append(self.buf1.pop())
        return self.buf2.pop()
        

    def peek(self) -> int:
        if not self.buf2:
            while self.buf1:
                self.buf2.append(self.buf1.pop())
        return self.buf2[-1]
        

    def empty(self) -> bool:
        return not self.buf1 and not self.buf2
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
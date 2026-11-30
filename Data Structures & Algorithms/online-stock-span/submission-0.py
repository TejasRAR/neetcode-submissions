class StockSpanner:

    def __init__(self):
        self.stack = []
        self.span = []

    def next(self, price: int) -> int:
        #for s in self.stack:
            count = 1
            while self.stack and self.stack[-1] <= price:
                self.stack.pop()
                count += self.span.pop()
            self.span.append(count)

            self.stack.append(price)
        
            return self.span[-1]
# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
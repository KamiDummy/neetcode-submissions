class BrowserHistory:

    def __init__(self, homepage: str):
        self.prev = [homepage]
        self.forw = []

    def visit(self, url: str) -> None:
        self.prev.append(url)
        self.forw = []

    def back(self, steps: int) -> str:
        for i in range(min(steps, len(self.prev))):
            if len(self.prev) <= 1:
                break
            self.forw.append(self.prev.pop())

        return self.prev[-1]

    def forward(self, steps: int) -> str:
        for i in range(min(steps, len(self.forw))):
            self.prev.append(self.forw.pop())
        return self.prev[-1]
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)
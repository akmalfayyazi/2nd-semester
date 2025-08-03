class BrowserHistory:
    def __init__(self, homepage: str):
        self.history = [homepage]
        self.current = 0

    def visit(self, url: str) -> None:
        self.history = self.history[:self.current + 1]
        self.history.append(url)
        self.current += 1

    def back(self, steps: int) -> str:
        self.current = max(0, self.current - steps)
        return self.history[self.current]

    def forward(self, steps: int) -> str:
        self.current = min(len(self.history) - 1, self.current + steps)
        return self.history[self.current]

# Function to process commands and arguments
def process_browser_history(commands, arguments):
    output = []
    browser = None
    
    for cmd, arg in zip(commands, arguments):
        if cmd == "BrowserHistory":
            browser = BrowserHistory(arg[0])
            output.append(None)
        elif cmd == "visit":
            browser.visit(arg[0])
            output.append(None)
        elif cmd == "back":
            result = browser.back(arg[0])
            output.append(result)
        elif cmd == "forward":
            result = browser.forward(arg[0])    
            output.append(result)
    
    return output

# Test case
commands = ["BrowserHistory","visit","visit","visit","back","back","forward","visit","forward","back","back"]
arguments = [["leetcode.com"],["google.com"],["facebook.com"],["youtube.com"],[1],[1],[1],["linkedin.com"],[2],[2],[7]]

# Run the test case
result = process_browser_history(commands, arguments)
print(result)   
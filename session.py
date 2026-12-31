class ToolSession:
    version = "0.1"
    def __init__(self, username="guest"):
        self.username = username
        self.runs = []

    def record_run(self, tool_name):
        self.tool_name = tool_name
        self.runs.append(tool_name)

    def summary(self):
        total = len(self.runs)
        print("--------------------------------------------------------------")
        print(f"      python-backen-sprint version:{ToolSession.version}      ")
        used = ", ".join(self.runs) if self.runs else "None yet"
        return f"Session for {self.username} | Runs: {total} | Tools used: {used}"

def main():
    toolsession = ToolSession("Suhail")
    toolsession.record_run("cipher.py")
    print(toolsession.summary())

if __name__ == "__main__":
    main()
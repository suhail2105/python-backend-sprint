from session import ToolSession
import subprocess
import sys

def main():
    name = input("Enter your name: ").strip()
    session = ToolSession(name or "Guest")

    while True:
        option = input("1)Cipher\n2)Summary\n3)Exit\nInput option: ").strip()

        if option == "1":
            subprocess.run([sys.executable, "cli.py"])
            session.record_run("cli.py")

        elif option == "2":
            print(session.summary())

        elif option == "3":
            print("Thank you for using our program !")
            break

        else:
            print("Invalid option chosen !")

if __name__ == "__main__":
    main()

from session import ToolSession
import subprocess
import sys

def main():
    name = input("Enter your name: ").strip()
    session = ToolSession(name or "Guest")

    while True:
        option = input("1)Cipher\n2)Counter\n3)Create quiz\n4)Madlibs game\n5)Receipt maker\n6)SIP calculator\n7)Summary log\n8)Exit\nInput option: ").strip()

        if option == "1":
            subprocess.run([sys.executable, "cli.py"])
            session.record_run("cli.py")

        elif option == "2":
            subprocess.run([sys.executable, "countdown_timer.py"])
            session.record_run("countdown_timer.py")

        elif option == "3":
            subprocess.run([sys.executable, "create_quiz.py"])
            session.record_run("create_quiz.py")

        elif option == "4":
            subprocess.run([sys.executable, "madlibs.py"])
            session.record_run("madlibs.py")

        elif option == "5":
            subprocess.run([sys.executable, "receipt_maker.py"])
            session.record_run("receipt_maker.py")

        elif option == "6":
            subprocess.run([sys.executable, "sip_calculator.py"])
            session.record_run("sip_calculator.py")

        elif option == "7":
            print(ToolSession.summary())
            
        elif option == "8":
            print("Thank you for using our program !")
            break

        else:
            print("Invalid option chosen !")

print(ToolSession.summary())

if __name__ == "__main__":
    main()

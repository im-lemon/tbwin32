from getpass import getuser
import platform
import subprocess
import os

ban = """                                                
      ▄▄                      ▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄  
 ██   ██            ▀▀        ▀▀▀▀████ ▀▀▀▀████ 
▀██▀▀ ████▄ ██   ██ ██  ████▄   ▄▄██▀     ▄██▀  
 ██   ██ ██ ██ █ ██ ██  ██ ██     ███▄  ▄███▄▄▄ 
 ██   ████▀  ██▀██  ██▄ ██ ██ ███████▀ ████████ 
                                                
                                                """

# AI ######################################################

from pathlib import Path
import sys

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

SHELL_DIR = BASE_DIR / "shell"

env = os.environ.copy()
env["PATH"] = str(SHELL_DIR) + os.pathsep + env["PATH"]

# END AI ###################################################


def show_banner():
    print(ban)

def cls():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system(
            "clear"
        )

def main():
    cls()
    show_banner()
    while True:
        try:
            command = input(f"{getuser()}@{platform.uname()[1]}: $ ")
        except KeyboardInterrupt:
            cls()
            show_banner()
            command = input(f"{getuser()}@{platform.uname()[1]}: $ ")

        if command == "clear" or command == "cls":
            cls()

        elif command == "banner":
            show_banner()
        elif command == "bannerc":
            cls()
            show_banner()

        elif command == "that-picture" or command == "that-pic":
            cls()
            print("tbwin32: A tiny, portable bash environment based on win-bash with custom commands.")
            print("tbwin32@fakedev: $ banner")
            show_banner()
            command = input("tbwin32@fakedev: $ ")

            subprocess.run([
            str(SHELL_DIR / "bash.exe"), "-c", command
                ],
                env=env)

        elif command.startswith("cd"):
            path = command.split(" ", 1)[1]
            os.chdir(path)

        elif command == "exit":
            cls()
            show_banner()
            print()
            print("tbwin: Bye!")
            break

        elif command == "uname":
            print(f"{platform.system()} (tbwin32)")

        elif command .startswith("secho"):
            cls()
            subprocess.run(
                [
                    r".\shell\bash.exe",
                    "-c",
                    f"echo {command.split(" ",1)[1]}"
                ],
                env=env
            )
        
        elif command == "tbwin-info" or command == "tbwin-i":
            cls()
            show_banner()
            print(f"USER NAME: {getuser()}")
            print(f"HOST NAME: {platform.uname()[1]}")
            print(f"OS: {platform.system()} ({platform.release()}: {platform.version()})")
            print(f"MACHINE: {platform.machine()}")
            print(f"PYTHON VESION: {platform.python_version()}")
            print("SHELL: Bash (tbwin32)")

            print(f"CPU COUNT: {os.cpu_count()}")
            print()
        else:
            subprocess.run([
                str(SHELL_DIR / "bash.exe"), "-c", command
            ],
            env=env)

main()
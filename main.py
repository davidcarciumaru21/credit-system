from colorama import Fore, Style
from user import User
import pyrebase
import sys
import time 

title: str = r"""
  ___ _            _      ___         _        ___            _ _ _        ___         _             
 / __| |_ __ _ _ _| |_   / __|___  __| |___   / __|_ _ ___ __| (_) |_ ___ / __|_  _ __| |_ ___ _ __  
 \__ \  _/ _` | '_|  _| | (__/ _ \/ _` / -_) | (__| '_/ -_) _` | |  _(_-< \__ \ || (_-<  _/ -_) '  \ 
 |___/\__\__,_|_|  \__|  \___\___/\__,_\___|  \___|_| \___\__,_|_|\__/__/ |___/\_, /__/\__\___|_|_|_|
                                                                               |__/                                                         
"""

commandsList: list[str] = ["help", "create user", "add credits", "remove credits", "display ladder", "remove user"]
usersList: list[User] = []
version = "0.5.3"

config = {
    "apiKey": "AIzaSyDAjrIVlmENDpP-r8Le0H9BHCPVktOaW28",
    "authDomain": "credit-system-a6503.firebaseapp.com",
    "databaseURL": "https://credit-system-a6503-default-rtdb.firebaseio.com",
    "projectId": "credit-system-a6503",
    "storageBucket": "credit-system-a6503.firebasestorage.app",
    "messagingSenderId": "652378166881",
    "appId": "1:652378166881:web:481a8704282a3f419b3c20",
    "measurementId": "G-QDBPB4RPHM"
}
firebase = pyrebase.initialize_app(config)
db = firebase.database()

def loadData() -> None:
    try:
        usersData = db.child("users").get()
    except Exception as e:
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}Cannot reach Firebase. Check network connection.{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}"
              f"{Fore.RED}The program will close in 5 seconds.{Style.RESET_ALL}")
        for i in range(5, 0, -1):
            print(f"{Fore.BLUE}{i} second(s) remaining {Style.RESET_ALL}", end="\r", flush=True)
            time.sleep(1)

        print('')
        sys.exit()
    
    usersList.clear()
    usersData: object = db.child("users").get()
    if usersData.each() is not None:
        for user in usersData.each():
            data: any = user.val()
            user: User = User(data["userName"], db, data["credits"])
            usersList.append(user)
    usersList.sort(key=lambda user: user.credits, reverse=True) 

loadData()

def getCommand() -> str:
    print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter a command:{Style.RESET_ALL}")
    command: str = input(
        f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}")

    if command not in commandsList:
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}Unavalabile command entered{Style.RESET_ALL}")
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Type 'help' to see all the possible commands{Style.RESET_ALL}")
    else:
        return command

def selectUser() -> User:
    for idx, user in enumerate(usersList, start=1):
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}{idx} : {user.userName}{Style.RESET_ALL}")

    while True:
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter the username/index of the user you want to select:{Style.RESET_ALL}")
        selectionInput = input(f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}").strip()

        try:
            selection = int(selectionInput)
            selection -= 1
            if not (0 <= selection < len(usersList)):
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}Invalid index entered{Style.RESET_ALL}")
                continue
        except ValueError:
            selection = None
            for idx, user in enumerate(usersList):
                if selectionInput.lower() == user.userName.lower():
                    selection = idx
                    break
            if selection is None:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}Invalid selection entered{Style.RESET_ALL}")
                continue

        if User._confirm(
            f"{Fore.BLUE}Are you sure you want to select this user: {Style.RESET_ALL}"
            f"{Fore.YELLOW}{usersList[selection].userName}{Style.RESET_ALL} "
            f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
        ):
            return usersList[selection]
        
def help() -> None:
    for idx, command in enumerate(commandsList, start=1):
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}{idx} : {command}{Style.RESET_ALL}")

def displayLadder() -> None:
    if not usersList:
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}No users to display{Style.RESET_ALL}")
        return

    length = len(usersList)
    third = length // 3 

    for idx, user in enumerate(usersList, start=1):
        if idx <= third:  
            color = Fore.GREEN
        elif idx <= length - third:  
            color = Fore.YELLOW
        else:  
            color = Fore.RED

        print(f"{color}{idx} : {user.userName} : {user.credits}{Style.RESET_ALL}")

def removeUser() -> None:
    userToBeRemoved: User = selectUser()

    if not User._confirm(
        f"{Fore.BLUE}Are you sure you want to delete this user: {Style.RESET_ALL}"
        f"{Fore.YELLOW}{userToBeRemoved.userName}{Style.RESET_ALL} "
        f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
    ):
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.YELLOW}User removal cancelled{Style.RESET_ALL}")
        return

    try:
        db.child("users").child(userToBeRemoved.dbUserName).remove()

        usersList.remove(userToBeRemoved)

        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.GREEN}User '{userToBeRemoved.userName}' removed successfully{Style.RESET_ALL}")
    except Exception as e:
        print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}Error removing user: {e}{Style.RESET_ALL}")

def main() -> None:
    print(f"{Fore.GREEN}{title}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}{version}{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Type 'help' to see all the possible commands{Style.RESET_ALL}")

    while True:
        loadData()
        command: str = getCommand()
        match command:
            case "help":
                help()
            case "create user":
                user: User = User.textInit(db)
                usersList.append(user)
            case "add credits":
                user: User = selectUser()
                user.textAddCredits();
            case "remove credits":
                user: User = selectUser()
                user.textRemoveCredits()
            case "display ladder":
                displayLadder()
            case "remove user":
                removeUser()

main()
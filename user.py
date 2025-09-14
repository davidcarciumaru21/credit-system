from colorama import Fore, Style

class User:

    def __init__(self, userName: str, db: object, credits: int = 0, ) -> None:
        self.credits: int = credits
        self.userName: str = userName
        self.dbUserName: str = self.userName.replace(' ', '_')
        self.db = db
        self.save(self.db)

    def __str__(self) -> str:
        return (
            f"{Fore.BLUE}{self.userName}{Style.RESET_ALL}: "
            f"{Fore.GREEN}{self.credits} credits{Style.RESET_ALL}"
        )

    def __repr__(self) -> str:
        return f"firstName: {self.userName} credits: {self.credits}"

    def addCredit(self, value: int):
        self.credits += value
        self.save(self.db)

    def removeCredit(self, value: int):
        self.credits -= value
        self.save(self.db)

    def _toDict(self) -> dict:
        return {
            "userName": self.userName,
            "credits": self.credits
        }

    def save(self, db: object) -> None:
        userRef: any = db.child("users").child(self.dbUserName)
        userRef.set(self._toDict())

    @staticmethod
    def _confirm(prompt: str) -> bool:
        while True:
            print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{prompt}")
            response = input(f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}").strip().lower()
            if response in ("y", "n"):
                return response == "y"
            print(
                f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}The confirmation must be {Fore.GREEN}y{Style.RESET_ALL}"
                f"/{Fore.RED}n{Style.RESET_ALL}"
            )

    @staticmethod
    def textInit(db: object) -> "User":
        while True:
            print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter the user name of the user:{Style.RESET_ALL}")
            userName = input(
                f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}"
            ).strip()

            if User._confirm(
                f"{Fore.BLUE}Are you sure you want to enter this user name: {Style.RESET_ALL}"
                f"{Fore.YELLOW}{userName}{Style.RESET_ALL} "
                f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
            ):
                break

        while True:
            try:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter the number of credits at the start:{Style.RESET_ALL}")
                credits = int(input(
                        f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}"
                    ).strip())
            except ValueError:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}You must enter a number{Style.RESET_ALL}")
                continue

            if User._confirm(
                f"{Fore.BLUE}Are you sure you want to enter this number of credits: {Style.RESET_ALL}"
                f"{Fore.YELLOW}{credits}{Style.RESET_ALL} "
                f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
            ):
                break

        return User(userName, db, credits)

    def textAddCredits(self):
        while True:
            try:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter the number of credits you want to add:{Style.RESET_ALL}")
                value = int(input(
                        f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}"
                    ).strip())
            except ValueError:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}You must enter a number{Style.RESET_ALL}")
                continue

            if User._confirm(
                f"{Fore.BLUE}Are you sure you want to add this number of credits: {Style.RESET_ALL}"
                f"{Fore.YELLOW}{value}{Style.RESET_ALL} "
                f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
            ):
                break

        self.addCredit(value)
    
    def textRemoveCredits(self):
        while True:
            try:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.BLUE}Enter the number of credits you want to remove:{Style.RESET_ALL}")
                value = int(input(
                        f"{Fore.MAGENTA}User > {Style.RESET_ALL}{Fore.YELLOW}"
                    ).strip())
            except ValueError:
                print(f"{Fore.MAGENTA}System > {Style.RESET_ALL}{Fore.RED}You must enter a number{Style.RESET_ALL}")
                continue

            if User._confirm(
                f"{Fore.BLUE}Are you sure you want to remove this number of credits: {Style.RESET_ALL}"
                f"{Fore.YELLOW}{value}{Style.RESET_ALL} "
                f"{Fore.GREEN}y{Style.RESET_ALL}/{Fore.RED}n{Style.RESET_ALL}"
            ):
                break

        self.removeCredit(value)
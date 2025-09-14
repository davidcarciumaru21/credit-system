from user import User
import pyrebase

user1: User = User("test", 100)
user1.addCredit(10)
user1.removeCredit(5)
user2: User = User("Carciumaru David Andrei", 10)
user2.addCredit(50)
config = {
    "apiKey": "AIzaSyDAjrIVlmENDpP-r8Le0H9BHCPVktOaW28",
    "authDomain": "credit-system-a6503.firebaseapp.com",
    "databaseURL": "https://credit-system-a6503-default-rtdb.firebaseio.com",
    "projectId": "credit-system-a6503",
    "storageBucket": "credit-system-a6503.firebasestorage.app",
    "messagingSenderId": "652378166881",
    "appId": "1:652378166881:web:481a8704282a3f419b3c20",
    "measurementId": "G-QDBPB4RPHM",
    "databaseURL": "https://credit-system-a6503-default-rtdb.firebaseio.com"
}
firebase: object = pyrebase.initialize_app(config)
db: object = firebase.database()
user1.save(db)
user2.save(db)

allUsers: list[User] = []
usersData: object = db.child("users").get()
if usersData.each() is not None:
    for u in usersData.each():
        data: any = u.val()
        user: User = User(data["userName"], data["credits"])
        allUsers.append(user)

for user in allUsers:
    print(user)

a = User.textInit()
a.textAddCredits()
a.textRemoveCredits()
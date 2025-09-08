
import json
import random
import string
from pathlib import Path

class Bank:
    database = Path("data.json")
    Data = []

    try:
        if database.exists():
            with open(database) as fs:
                Data = json.load(fs)
        else:
            print("file not found, creating new one...")
            Data = []
    except Exception as err:
        print(f"Error:- {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, 'w') as fs:
            json.dump(cls.Data, fs, indent=4)

    @classmethod
    def __accountgenerator(cls):
        alpha = random.choices(string.ascii_letters, k=3)
        num = random.choices(string.digits, k=3)
        spchar = random.choices("!@#$%&*", k=1)
        acc_id = alpha + num + spchar
        random.shuffle(acc_id)
        return "".join(acc_id)
    
    #------------Options for Create User Account-------------

    def create_account(self):
        Data = {
            "name": input("Enter Your Name: "),
            "age": int(input("Enter Your Age: ")),
            "email": input("Enter Your Email: "),
            "pin": int(input("Enter Your 4 Digit Pin: ")),
            "account_number": self.__accountgenerator(),
            "balance": 0
        }
        if Data['age'] < 18 or len(str(Data['pin'])) != 4:
            print("You are not eligible to open an account")
        else:
            print(" Account Created Successfully")
            for i in Data:
                print(f"{i}: {Data[i]}")
            print("Note your account number.")

            Bank.Data.append(Data)
            Bank.__update()

    #------------Deposit Money in Account-------------

    def depositMoney(self):
        accnum = input("Enter Your Account Number: ")
        pin = int(input("Enter Your Pin: "))

        userdata = [i for i in Bank.Data if i['account_number'] == accnum and i['pin'] == pin]

        if userdata == False:
            print("no details found")
        else:
            amount = int(input("Enter The Amount you want to deposit: "))
            if amount > 10000 or amount < 0:
                print("Your amount is to high you can deposit only 10000 at a time")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("Amount Deposited Successfully")


    #------------Withdraw Money from Account-------------

    def withdrawMoney(self):
        accnum = input("Enter Your Account Number: ")
        pin = int(input("Enter Your Pin: "))

        userdata = [i for i in Bank.Data if i['account_number'] == accnum and i['pin'] == pin]

        if userdata == False:
            print("no details found")
        else:
            amount = int(input("Enter The Amount you want to withdraw: "))
            if amount > userdata[0]['balance'] < amount:
                print("You don't have enough balance")          
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("Amount Withdraw Successfully")


    #------------Check Balance-------------

    def checkBalance(self):
        accnum = input("Enter Your Account Number: ")
        pin = int(input("Enter Your Pin: "))
        print("User Data:\n")

        # Filter user from Bank.Data
        userdata = [i for i in Bank.Data if i['account_number'] == accnum and i['pin'] == pin]

        if userdata:  # check if not empty
            user = userdata[0]
            for key, value in user.items():
                print(f"{key}: {value}")
        else:
            print("Invalid account number or pin.")


    #------------Update User Account-------------

    def updateAccount(self):
        accnum = input("Enter Your Account Number: ")
        pin = int(input("Enter Your Pin: "))
        print("User Data:\n")

        # Filter user from Bank.Data
        userdata = [i for i in Bank.Data if i['account_number'] == accnum and i['pin'] == pin]

        if userdata:  # check if not empty
            user = userdata[0]
            for key, value in user.items():
                print(f"{key}: {value}")
        else:
            print("Invalid account number or pin.")
        
        # -----------Update user data------------

        user['name'] = input("Enter Your Name: ")
        user['email'] = input("Enter Your Email: ")
        user['pin'] = int(input("Enter Your 4 Digit Pin: "))
        Bank.__update()
        print("✅Account Updated Successfully")

    # -----------Delete User Account-------------

    def deleteAccount(self):
        accnum = input("Enter Your Account Number: ")
        pin = int(input("Enter Your Pin: "))

        # find matching account
        userdata = [i for i in Bank.Data if i['account_number'] == accnum and i['pin'] == pin]

        if not userdata:  # if list is empty
            print(" No account found with given details")
        else:
            Bank.Data.remove(userdata[0])  # remove the first match
            Bank.__update()  # save changes
            print(" Account Deleted Successfully")


user = Bank()



print("Press 1 to Create Account")
print("press 2 to Deposit Money")
print("press 3 to Withdraw Money")
print("press 4 to Check Balance")
print("press 5 to Update Account")
print("press 6 to Delete Account")

choice = int(input("Enter Your Choice: "))

if choice == 1:
    user.create_account()

if choice == 2:
    user.depositMoney()

if choice == 3:
    user.withdrawMoney()

if choice == 4:
    user.checkBalance()

if choice == 5:
    user.updateAccount()

if choice == 6:
    user.deleteAccount()
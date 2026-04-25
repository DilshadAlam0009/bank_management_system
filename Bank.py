import json 
import random
import string
from pathlib import Path

class Bank:
    database = 'data.json'
    data =[]
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
                
        else:
            print("no such file exist: ")
    except Exception as err:
        print(f"eror occure due to {err}")

 
    @staticmethod  
    def __update():
        with open(Bank.database,"w") as fs:
            fs.write(json.dumps(Bank.data))

    @staticmethod
    def __accountgenerate():
        alpha=random.choices(string.ascii_letters,k=3) 
        num=random.choices(string.digits,k=3) 
        spcchar=random.choices("!@#$%^&*",k=1)
        id= alpha + num + spcchar
        random.shuffle(id)
        return "".join(id)

    def CreateAccount(self):
        info = {
            "name":input("tell your name :- "),
            "age":int(input("enter your age :- ")),
            "email":input("enter your email :- "),
            "pin":int(input("enter your 4 number  pin :- ")),
            "accountno":Bank.__accountgenerate(),
            "balance":0
        }
        if info['age'] < 18 or len(str(info['pin'])) != 4:
            print("sorry you can create a acount : ")
        else:
            print("account has been created sucessfully: ")
            for i in info:
                print(f"{i} : {info[i]}")
            print("pls Notedown your account number: ")
            Bank.data.append(info)
            Bank.__update()
    
    def deposit(self):
        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno']==accountnumber and i['pin']==pin]

        if userdata == False:
            print("no such data found")
        else:
            amount = int(input("how much you want to deposit: "))
            if amount>10000 and amount<0:
                print("sorry the ammount is not valid : ")
            else:
                userdata[0]['balance']+=amount
                Bank.__update()
                print("amount deposit sucessfully: ")
    def deposit(self):
        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno'] == accountnumber and i['pin']==int(pin)]
        if userdata == False:
            print("no such data found")
        else:
            amount = int(input("how much you want to deposit: "))
            
            if amount > 10000 and amount<0:
                print("sorry the ammount is not valid : ")
            else:
                userdata[0]['balance'] += amount
                Bank.__update()
                print("amount deposit sucessfully: ")

    def  withdraw(self):
        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno']==accountnumber and i['pin']==int(pin)]
        if userdata == False:
            print("no such data found")
        else:
            amount = int(input("how much you want to withdraw: "))
           
            if userdata [0]['balance'] < amount:
                print("sorry the ammount is not valid : ")
            else:
                userdata[0]['balance'] -= amount
                Bank.__update()
                print("amount withdraw sucessfully: ")
    

    def details(self):
        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno']==accountnumber and i['pin']==int(pin)]
        for i in userdata[0]:
            print(f"{i} : {userdata[0][i]}")

    def updatedetails(self):
        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno']==accountnumber and i['pin']==int(pin)]
        print("NOTE:- you can not change your age,accountnumber,balance: ")
        new_name=input("enter your new name or press  enter to leave it : ")
        new_pin =input("Enter you new Pin or pres enter to leave: ")
        if new_name == "":
            userdata[0]["name"]=userdata[0]["name"]
        else:
            userdata[0]["name"]=new_name
        
        if new_pin == "":
            userdata[0]["pin"]=userdata[0]["pin"]
        else:
            userdata[0]["pin"]=int(new_pin)
        
        print("Updated Successfully: ")
        Bank.__update()

    def Deleteaccount(self):

        accountnumber = input("enter your acount number: ")
        pin = input("enter your pin: ")
        userdata = [i for i in Bank.data if i['accountno']==accountnumber and i['pin']==int(pin)]

        De = input(print("press D to if you reallly want to delete: "))

        if De =='D' or De =='d':
           index = Bank.data.index(userdata[0])
           Bank.data.pop(index)
           print("Account Deleted Sucessfully :- ")
           Bank.__update()
        else:
            print("Thank You For Your Response: ")




user = Bank()
print("Press 1 for creating a account: ")
print("Press 2 for Deposit a account: ")
print("Press 3 for withdraw money: ")
print("Press 4 for details: ")
print("Press 5 for update your details: ")
print("Press 6 for delete a account: ")

check =int(input("Tell your response: "))
if check==1:
    user.CreateAccount()
if check == 2:
    user.deposit()
if check==3:
    user.withdraw()
if check==4:
    user.details()
if check==5:
    user.updatedetails()
if check==6:
    user.Deleteaccount()
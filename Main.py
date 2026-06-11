import json
import random
import string
from pathlib import Path




class Bank:
    database ='data.json'
    data=[]
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                data=json.loads(fs.read())
        else:
            print("no such file exist")        
    except Exception as err:
        print(f"an exception occured as {err}")        
    
    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(Bank.data))
    
    @classmethod
    def __accountgenrate(cls):
        alpha=random.choices(string.ascii_letters,k=3)
        num=random.choices(string.digits,k=3)
        spchar=random.choices("!@#$%^&*",k=1)
        id= alpha+num+spchar
        random.shuffle(id)
        return "".join(id)
    
    

    def creataccount(self):
        info = {
            "name": input("Enter your name: "),
            "age": int(input("Enter your age: ")),
            "email": input("Enter your email: "),
            "pin": int(input("Enter your pin: ")),
            "accountNo.": Bank.__accountgenrate(),
            "balance": 0
        }
        if info['age'] <18 or len(str(info['pin'])) != 4:
            print("you are not create an account")
        else:
            print("account created successfully")
            for i in info:
                print(f"{i}: {info[i]}")
            print("please note down your account number for future use")    
            
            Bank.data.append(info)
            Bank.__update()
            
    
    def depositemoney(self):     
        accnumber= input("Enter your account number: ")
        pin= int(input("Enter your pin: "))
        
        userdata=[i for i in Bank.data if i['accountNo.']== accnumber and i['pin'] ==pin]
        
        if userdata == False:
            print("Soory no data found")
        else:
            amount= int(input("Enter the amount you want to deposite: ")) 
            if amount > 10000 or amount <=0: 
                print("you can not deposite more than 10000 at a time") 
            else:
                print(userdata)
                userdata[0]['balance']+=amount
                Bank.__update()  
                print("amount deposite successfully")  
                  
        
    def withdrawmoney(self):
        accnumber=input("please enter your account number ")
        pin=int(input("please enter your pin "))
        
        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        
        if userdata == False:
            print("Sorry no data found")
        else:
            amount=int(input("how much you want to withdraw: "))
            if userdata[0]['balance']<amount:
                print("Your balance is low")
            
            else:
                
                userdata[0]['balance']-=amount
                Bank.__update()
                print("Amount withdrew sussessfully ")     
                
                  
    def showdetails(self):
        accnumber=input("please tell your account number:")
        pin= int(input("please tell your pin aswell "))  
        
        userdata=[i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        print("your information are \n\n\n")
        for i in userdata[0]:
            print(f"{i}: {userdata[0][i]}")              

    def updatedetails(self):
        accnumber=input("please tell your account number: ")
        pin=int(input("please tell your pin aswell "))
        
        userdata= [i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        
        if userdata==False:
            print("no such user found ")
        else:
            print("you cannot change the age, account number, balance") 
            print("Fill the details for change or leave it empty if no change")
            
            newdata={
                "name": input("please tellyour name or press enter:"),
                "email": input("please tell your new Email or press enter to skip: "),
                "pin": input("Enter  new Pin or press enter to skip:")
                
            }
            
            if newdata["name"]=="":
                newdata["name"]=userdata[0]['name']   
            if newdata["email"]=="":
                newdata["email"]=userdata[0]['email']          
            if newdata["pin"]=="":
                newdata["pin"]=userdata[0]['pin']
                
            newdata["accountNo."]=userdata[0]['accountNo.']
            newdata["balance"]=userdata[0]['balance']
            newdata["age"]=userdata[0]['age']
            
            if type(newdata['pin'])==str:
                newdata['pin']=int(newdata['pin'])   
                
            for i in newdata:
                if newdata[i] == userdata[0][i]:
                    continue
                else:
                    userdata[0][i]=newdata[i]
                    
            Bank.__update()
            print("details updated sussessfully")             
            
    def deleteaccount(self):
        accnumber=input("please tell your account number: ")
        pin=int(input("please tell your pin aswell "))
        
        userdata= [i for i in Bank.data if i['accountNo.']==accnumber and i['pin']==pin]
        
        if userdata==False:
            print("no such user found ")
        else:
            check= input("are you sure you want to delete your account? yes or no: ")
            if check=='n' or check=='N':
                print("account deletion cancelled")
            else:
                index=Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully")
                Bank.__update()        
            
            
user=Bank()
print("Press 1 forcreationg an account ")
print("Press 2 for Deposite money an account ")
print("Press 3 for Withdrawing  the money ")
print("Press 4 for details  ")
print("Press 5 for updating the details")
print("Press 6 for deleting the account ")

check= int(input("Tell your choice: "))

if check==1:
    user.creataccount()
elif check==2:
    user.depositemoney() 
elif check==3:
    user.withdrawmoney()
elif check==4:
    user.showdetails()
elif check==5:
    user.updatedetails()
elif check==6:
    user.deleteaccount()
else:
    print("invalid input")                   
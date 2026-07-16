import csv
class Bank:
    def __init__(self):
        print("Welcome to the Bank....")
    def add_to_records(self):
        self.name=input("Enter name of the user:")
        self.pno=input("Enter phone number of the user:")
        self.addr=input("Enter address of the user:")
        self.acc=input("Enter the account number of the user")
        self.__bal=0
        self.__pin=input("Enter the pin of the user")
        try:
            f=open("records.csv","r")
            rd=csv.reader(f)
            data=list(rd)
            found=False
            for i in data:
                if(i[3]==self.acc):
                    found=True
                    f.close()
                    break
            if(found==False):
                f2=open("records.csv","a",newline="")
                wr=csv.writer(f2)
                wr.writerow([self.name,self.pno,self.addr,self.acc,self.__bal,self.__pin])
                f2.close()
                print("The new user successfully added to the database...")
            else:
                print("The user already exists in the database....")
        except FileNotFoundError:
            f=open("records.csv","a",newline="")
            wr=csv.writer(f)
            wr.writerow([self.name,self.pno,self.addr,self.acc,self.__bal,self.__pin])
            f.close()
    def withdraw_amount(self):
        self.amount=int(input("Enter the amount you want to withdraw from the account:"))
        acc=input("Enter the account number from which you want to withdraw money")
        f=open("records.csv","r")
        rd=csv.reader(f)
        data=list(rd)
        transaction=False
        found=False
        for i in data:
            if(i[3]==acc):
                found=True
                pin=input("Enter the pin of the account:")
                if(pin==i[5]):
                    if(self.amount<=int(i[4])):
                        balance=int(i[4])
                        balance=balance-self.amount
                        i[4]=str(balance)
                        transaction=True
                        break
                    else:
                        print("Insufficient balance in the account transaction failed....")
                else:
                    print("Sorry incorrect pin entered transaction cannot be processed further....")
                    transaction=False
                    break
        if(found==True and transaction==True):
            f2=open("records.csv","w",newline="")
            wr=csv.writer(f2)
            wr.writerows(data)
            f2.close()
            print("Transaction successful balance updated")
        elif(found==True and transaction==False):
            print("Sorry bank account was found but transaction could not be processesd...")
        else:
            print("Sorry the bank account does not exist...")
        f.close()        
    def deposit_amount(self):
        self.amount=int(input("Enter the amount of money you wantto deposit in the bank:"))
        acc=input("Enter the account number in which you want to deposit the money:")
        f=open("records.csv","r")
        rd=csv.reader(f)
        data=list(rd)
        found=False
        for i in data:
            if(i[3]==acc):
                balance=int(i[4])
                balance+=self.amount
                i[4]=str(balance)
                found=True
                break
        if(found==True):
            f2=open("records.csv","w",newline="")
            wr=csv.writer(f2)
            wr.writerows(data)
            f2.close()
            print("Bank account found and amount successfully deposited in the account")
        else:
            print("Sorry! the entered bank account does not exists in the database")
        f.close()
    def update_details(self):
        acc=input("Enter the account number of the user you want to update details:")
        ch=int(input("Enter what you want to update:(1. Name 2. Phone_No 3. Adress 4. Pin)"))
        if(ch==1):
            try:
                f=open("records.csv","r")
                rd=csv.reader(f)
                data=list(rd)
                found=False
                for i in data:
                    if(acc==i[3]):
                        nname=input("Enter the updated name of the user:")
                        i[0]=nname
                        found=True
                        break
                if(found==True):
                    f2=open("records.csv","w",newline="")
                    wr=csv.writer(f2)
                    wr.writerows(data)
                    f2.close()
                else:
                    print("The account number does not exists in the dataabse:")
                f.close()
            except EOFError:
                print("Thank you.....")
        elif(ch==2):
            try:
                f=open("records.csv","r")
                rd=csv.reader(f)
                data=list(rd)
                found=False
                for i in data:
                    if(acc==i[3]):
                        nno=input("Enter the updated phone number of the user:")
                        if(len(nno)==10 and nno.isdigit()==True):
                            i[1]=nno
                            found=True
                            break
                        else:
                            print("Invalid phone number")
                if(found==True):
                    f2=open("records.csv","w",newline="")
                    wr=csv.writer(f2)
                    wr.writerows(data)
                    f2.close()
                else:
                    print("The account number does not exists in the database")
                f.close()
            except EOFError:
                print("Thank you....")
        elif(ch==3):
            try:
                f=open("records.csv","r")
                rd=csv.reader(f)
                data=list(rd)
                found=False
                for i in data:
                    if(acc==i[3]):
                        nadd=input("Enter new address of the user:")
                        i[2]=nadd
                        found=True
                        break
                if(found==True):
                    f2=open("records.csv","w",newline="")
                    wr=csv.writer(f2)
                    wr.writerows(data)
                    f2.close()
                else:
                    print("The account number does not exists in the database")
                f.close()
            except EOFError:
                print("Thank you...")
        elif(ch==4):
            try:
                f=open("records.csv","r")
                rd=csv.reader(f)
                data=list(rd)
                found=False
                pin_updated=False
                for i in data:
                    if(acc==i[3]):
                        opin=input("Enter current pin of your account")
                        found=True
                        if(i[5]==opin):
                            npin=input("Enter the new updated pin of your account")
                            if(len(npin)==4 and npin.isdigit()==True):
                                i[5]=npin
                                pin_updated=True
                                break
                            else:
                                print("Invalid pin....")
                                pin_updated=False
                        else:
                            print("The entered pin is wrong the so request cannot be proceeded further...")
                            break 
                if(found==True and pin_updated==True):
                    f2=open("records.csv","w",newline="")
                    wr=csv.writer(f2)
                    wr.writerows(data)
                    f2.close()
                elif(found==True and pin_updated==False):
                    print("Account exists but pin cannot be updated")
                else:
                    print("The account number does not exists in the database")
                f.close()
            except EOFError:
                print("Thank you....")
        else:
            print("Sorry! Invalid Choice....")
    def delete_details(self):
        acc=input("Enter the account number of te user which is to be delted:")
        try:
            f=open("records.csv","r")
            rd=csv.reader(f)
            data=list(rd)
            found=False
            for i in data:
                if(acc==i[3]):
                    found=True
                    data.remove(i)
                    break
            if(found==True):
                f2=open("records.csv","w",newline="")
                wr=csv.writer(f2)
                wr.writerows(data)
                f2.close()
            else:
                print("Bank account does not exists in the database:")
            f.close()
        except:
            print("Unable to access the records.")
    def search_acc(self):
        acc=input("Enter the account number of the user:")
        found=False
        try:
            f=open("records.csv","r")
            rd=csv.reader(f)
            data=list(rd)
            for i in data:
                if(acc==i[3]):
                    found=True
                    print("Name of the account holder is:",i[0])
                    print("Phone number of the user is:",i[1])
                    print("Address of the user is:",i[2])
                    print("Account number of the user is:",i[3])
                    print("Balance of the user is:",i[4])
                    break
                else:
                    found=False
            if(found==False):
                print("The user does not exists in the database")
            f.close()
        except EOFError:
            print("No records found....")
    def display(self):
        try:
            f=open("records.csv","r")
            rd=csv.reader(f)
            data=list(rd)
            if(len(data)==0):
                print("No record exists in the file")
            else:
                for i in data:
                        print("Name of the account holder is:",i[0])
                        print("Phone number of the user is:",i[1])
                        print("Address of the user is:",i[2])
                        print("Account number of the user is:",i[3])
                        print("Balance of the user is:",i[4])
        except FileNotFoundError:
            print("No file found...")
    def menu(self):
        print("Displaying Menu....")
        print("1. Add user")
        print("2. Withdraw amount")
        print("3. Deposit Amount")
        print("4. Update Details")
        print("5. Delete Details")
        print("6. Search from account")
        print("7. Display Details")
        print("8. Exit....")
        flag=True
        while(flag==True):
            ch=int(input("Enter your choice"))
            if(ch==1):
              self.add_to_records()
              flag=True
            elif(ch==2):
              self.withdraw_amount()
              flag=True
            elif(ch==3):
              self.deposit_amount()
              flag=True
            elif(ch==4):
              self.update_details()
              flag=True
            elif(ch==5):
              self.delete_details()
              flag=True
            elif(ch==6):
              self.search_acc()
              flag=True
            elif(ch==7):
              self.display()
              flag=True
            elif(ch==8):
              print("Exiting Program....")
              flag=False
            else:
                print("Invalid Choice Entered....")
b1=Bank()
b1.menu()                
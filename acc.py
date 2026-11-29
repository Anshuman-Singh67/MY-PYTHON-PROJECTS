class Account :
    def __init__(self, balance , acc_no):
        self.balance = balance
        self.account_no = acc_no

    def Credit(self , amount) :
        print (f"\033[32m{amount} , is credited to your bank acc .")
        self.balance += amount 
        print ("\033[32m Your new acc balance is " ,self.balance)

    def Debit(self , amount) :
        if amount <= self.balance :
            print (f"\033[32m{amount} , is debited from your bank acc .")
            self.balance -= amount
            print ("\033[32m Your new acc balance is " ,self.balance)
        else :
            print ("\033[30m NOT ENOUGH MONEY , SORRY !!")


user1 = Account(10000, 103050)

def transaction ():
    inp = input("\033[33m HEY HOW CAN I HELP YOU \n (SHOW BALANCE - BALANCE) \n (CREDIT - CREDIT) \n (DEBIT - DEBIT) \n (Nothing - Q) \n :- ")

    processed_inp = inp.lower().strip()

    if processed_inp == "balance" :
        print("\033[32m Your acc balance is : ", user1.balance)
        transaction()

    elif processed_inp == "credit":
        amt = int(input("\033[35m Enter how much you want to credit :- "))
        user1.Credit(amt)
        transaction()

    elif processed_inp == "debit":
        amt = int(input("\033[35m Enter how much you want to debit :- "))
        user1.Debit(amt)
        transaction()

    elif processed_inp == "q":
        print("\033[36m THANKS FOR VISITING , HAVE A NICE DAY ....")

    else :
        print("\033[30m ENTER A VALID INPUT")
        transaction()

transaction()




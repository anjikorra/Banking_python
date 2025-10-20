def check_balance(balance):
    print("----------------------------")
    print(f"Your current Balance is {balance:.2f} Rupees.")
    print("----------------------------")


def withdraw(balance):
    print("----------------------------")
    amount=float(input("Enter the Amount: "))
    print("----------------------------")
    if amount>balance:
        print("----------------------------")
        print("Not sufficient Amount")
        print("----------------------------")
        return 0
    elif amount<0:
        print("----------------------------")
        print("Amount must be greater then 0")
        print("----------------------------")
        return 0
    else:
        return amount

def deposite():
    print("----------------------------")
    amount=float(input("Enter the Amount: "))
    print("----------------------------")

    if amount<0:
        print("----------------------------")
        print("that is not valid amount")
        print("----------------------------")
        return 0
    else:
        return amount

def main():
    balance=0
    is_running=True

    while is_running:
        print("----------------------------")
        print("welcome to Python Bank")
        print("----------------------------")
        print("1.Balance")
        print("2.Deposite")
        print("3.WithDraw")
        print("4.Exit")
        print("----------------------------")

        option=input("select from (1-4): ")

        if option=="1":
            check_balance(balance)
        elif option=="2":
            amount=deposite()
            balance += amount
        elif option=="3":
            amount=withdraw(balance)
            balance -= amount
        elif option=="4":
            is_running=False
        else:
            print("----------------------------")
            print("Invalid option.Check Again!!")
            print("----------------------------")
    print("----------------------------")
    print("...thanks for visiting...")
    print("----------------------------")

if __name__=='__main__':
    main()

#Expense Tracker Project

expensesList =[] #list of all expenses in form of dictionary
print("welcome to Expense Tracker :")

while True:
    print("====MENU====")
    print("1. Add Expenses")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice=int(input("please enter your choice :"))

#1. ADD Expense
    if choice == 1:
        date =input("date of the expense?")
        category=input("on what you have spend the money")
        description=input("detail about expenses")
        amount=float(input("enter the amount:"))

        expense={
            "date" :date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expensesList.append(expense)
        print("\n Expense is added succesfully")

#2.VIEW ALL EXPENSES        
    elif choice == 2:
        if(len(expensesList)==0):
            print("no expenses added.")
        else:
            print("====this is all your expense====")
            count=1
            for eachexpense in expensesList:
                print(f"expense no.{count} -> {eachexpense["date"]},{eachexpense["category"]},{eachexpense["description"]},{eachexpense["amount"]}")
                count=count+1

#3. View Total Spending
    elif choice == 3:
        total=0
        for eachexpense in expensesList:
             total=total+eachexpense["amount"]

             print("\n TOTAL EXPENSE = ",total)


#4. EXIT
    elif choice == 4 :
        print("thanku for using it")
        break

    else:
        print("INVALID CHOICE. TRY AGAIN")

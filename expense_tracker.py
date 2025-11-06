import json

class Expenses:

    def __init__(self):
        self.file = '/Users/maheshm/Python AI & ML/py scripts/My_Expenses.json'
        try:
            with open(self.file,"x") as output:
                    json.dump({"My Expenses":[]}, output, indent=4)
                    output.close()
                    print("Tracker Created Successfully")
        except FileExistsError:
             print("Tracker Already Exists")

    def read_file(self):
         with open(self.file,'r') as expense:
              data = json.load(expense)
              return data
         
    def write_file(self,data):
         with open(self.file, 'w') as file:
            json.dump(data, file, indent=4)
        
    def add_expense(self,amt,dt,desc):
        exp = {"Amount":amt, "Date":dt, "Description":desc}
        data = self.read_file()
        if "My Expenses" in data:
            data["My Expenses"].append(exp)
        self.write_file(data)

    def view_expenses(self):
            data = self.read_file()
            for i in data["My Expenses"]:
                 print(i)
    
    def search_expense_by_date(self,dt):
        data = self.read_file()
        for i in data["My Expenses"]:
            if i["Date"] == dt:
                print(i)

    def calculate_total(self):
        total = 0
        data = self.read_file()
        for i in data["My Expenses"]:
            total += int(i["Amount"])
        print(f"Total Amount Spent: INR {total}")
         
    def delete_expense(self,amt,dt):
        data = self.read_file()
        for i in range(0,len(data["My Expenses"])):
            if data["My Expenses"][i]["Amount"] == amt and data["My Expenses"][i]["Date"] == dt:
                del data["My Expenses"][i]
                print("Expense Deleted!!")
                break
        else:
            print("Data Not Found")
        self.write_file(data)

mahesh = Expenses()

while True:
    menu = '''               To Add expense --> 1 \n
                To View all expenses --> 2 \n
                To Calculate Total --> 3 \n
                To Delete an expense --> 4 \n
                To Quit --> Q \n
                  '''
    print(menu)
    op = input("Enter your choice or Press [Q] to quit: ")
    print("---" * 20)
    if op == '1':
        amt = int(input("Enter Amount: "))
        dt = input("Enter Date: ")
        desc = input("Enter Description: ")
        mahesh.add_expense(amt,dt,desc)
        print("Thanks Mahesh, Expense added to your tracker!!")
        print("___" * 20)
    elif op == "2":
        mahesh.view_expenses()
        print("___" * 20)
    elif op == "3":
        mahesh.calculate_total()
        print("___" * 20)
    elif op == "4":
        amt = input("Enter Amount to be deleted: ")
        dt = input("Enter date of entry: ")
        mahesh.delete_expense(amt,dt)
        print("___" * 20)
    elif op.lower() == 'q':
        print("Data Entry Terminated!")
        print("___" * 20)
        break
    else:
        print("Invalid Input, Please enter [E/Q]: ")
        print("___" * 20)






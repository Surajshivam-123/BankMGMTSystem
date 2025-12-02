from database.connection import Database
from models.customer import Customer
from models.accounts import Accounts
from models.transaction import Transaction
from models.loanmanage import BANK_LOAN_MANAGEMENT_SYSTEM

class BankManagementSystem:
    def __init__(self):
        self.db=Database()
        self.db.connect()
        self.customer=Customer(self.db)
        self.account=Accounts(self.db)
        self.transaction=Transaction(self.db)
        
    def display_menu():
        print("\n" + "="*50)
        print("   BANK MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add New Customer")
        print("2. View Customer Details")
        print("3. Create Account")
        print("4. Deposit Money")
        print("5. Withdraw Money")
        print("6. Check Balance")
        print("7. Transaction History")
        print("8. View All Customers")
        print("9. Exit")
        print("="*50)
        
    def add_customer_menu(self):
        print("\n--- Add New Customer ---")
        first_name=input("First Name: ")
        last_name=input("Last Name: ")
        email=input("Email: ")
        phone=input("Phone No.: ")
        address=input("Address: ")
        dob=input("Date of Birth (YYYY-MM-DD)")
        
        customer_id=self.customer.add_customer(first_name,last_name,email,phone,address,dob)
        if(customer_id):
            print(f"Customer added Successfully {customer_id}")
        else:
            print("Failed to add Customer")
    
    def customer_details(self):
        customer_id=int(input("Customer-Id: "))
        customer=self.customer.get_customer(customer_id)
        if(customer):
            print("Name: ",customer['first_name']," ",customer['last_name'])
        else:
            print("Customer Not found")
            

    def create_account_menu(self):
        print('\n ---Create New Account ---')
        customer_id=int(input("Customer Id: "))
        print("Account Types: 1. Savings  2. Current  3. Fixed Deposit")
        account_type=['Savings','Current','Fixed Deposit']
        resp=int(input("Select Account Type(1,3): "))
        balance=int(input("Enter Initial balance: "))
        if(resp<1 or resp>3):
            print("Invalid Response")
            return None
        account_number=self.account.create_account(customer_id,account_type[resp-1],balance)
        if(account_number):
            print(f"Account Created Successfully! Account Number:{account_number}")
        else:
            print("Failed to create account.")
            
    def deposit_menu(self):
        print("\n--- Deposit Money ---")
        account_number=input("Account Number")
        amount=float(input("Enter Amount: "))
        success,message=self.transaction.deposit(account_number,amount)
        if(success):
            print(message)
        else:
            print("Failed to deposit amount")
    def withdraw_menu(self):
        print("\n---Withdraw Money---")
        account_number=input("Account_Number: ")
        amount=int(input("Amount: "))
        account=self.transaction.withdraw(account_number,amount)
        if account:
           print("Withdrawn Successfully")
        else :
            print("Account Not found")
            
    
    def check_balance_menu(self):
        account_number=input("Account Number")
        account=self.account.get_account(account_number)
        if(account):
            print("Bank Balance: ",account['balance'])
        else :
            print("Account does not exist")
            return None
        
    def transaction_history_menu(self):
        account_number=input("Account Number: ")
        transaction=self.transaction.get_transaction_history(account_number)
        if(transaction):
            for trans in transaction:
                print(f"\nDate: {trans['transaction_date']}")
                print(f"Type: {trans['transaction_type']}")
                print(f"Amount: ₹{trans['amount']}")
                print(f"Balance After: ₹{trans['balance_after']}")
                print(f"Description: {trans['description']}")
                print("-" * 40)
        else :
            print("No transactions found")
    
    def view_all_customers_menu(self):
        print("\n---All Customers---")
        customer=self.customer.get_all_customer()
        
        if(customer):
            for cust in customer:
                print("Customerid: ",cust['customer_id'])
                print("Name: ",cust['first_name']," ",cust['last_name'])
        else:
            print("No Customer Found")
    
    def control(self):
        self.display_menu()
        type=int(input("Enter one of the given option: "))
        if(type==1):
            self.add_customer_menu()
        elif(type==2):
            self.customer_details()
        elif(type==3):
            self.create_account_menu()
        elif(type==4):
            self.deposit_menu()
        elif(type==5):
            self.withdraw_menu()
        elif(type==6):
            self.check_balance_menu()
        elif(type==7):
            self.transaction_history_menu()
        elif(type==8):
            self.view_all_customers_menu()
        else:
            print("Invalid Option")
            
Branch1=BankManagementSystem()
Loan=BANK_LOAN_MANAGEMENT_SYSTEM(Branch1.db)
print("1.Accounts\n2.Loan")
choice=int(input("Enter Your Choice: "))
if(choice==1):
    Branch1.control()
elif(choice==2):
    Loan.control()

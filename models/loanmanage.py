from database.connection import Database
from loan import Loan
from loan_transaction import LoanTransaction

class BANK_LOAN_MANAGEMENT_SYSTEM:
    
    def __init__(self,db:Database):
        self.db=db
        self.loan=Loan(self.db)
        self.loanTransaction=LoanTransaction(self.db)
        
    def display_menu(self):
        print("\n" + "="*50)
        print("     BANK LOAN MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Take Loan (Apply for New Loan)")#
        print("2. Make Loan Repayment")#
        print("3. Check Loan Details")#
        print("4. View Payment History")
        print("5. View All Loans")#
        print("6. Check Overdue Loans")#
        print("="*50)     
    
    def take_loan(self):
        customer_id=int(input("Customer_id"))
        lt=['Personal','Mortgage','Car','Business','Student']
        print("Pick one: ")
        print('1.)Personal\n','2.)Mortgage\n','3,)Car\n','4,)Business\n','5,)Student\n')
        loan_type=int(input("loan_type: "))
        loan_purpose=input("loan_purpose: ")
        principal_amount=input("principal_amount: ")
        loan_duration=int(input("loan_duration: "))
        interest_rate=float(input("interest_rate: "))
        collateral_type=input("collateral_type: ") or "N/A"
        status=input("status: ")
        account_number=self.loan.create_loan_account(customer_id,lt[loan_type-1],loan_purpose,principal_amount,loan_duration,interest_rate,collateral_type,status)
        if(account_number):
            print(f"Account Created with AC/NO: {account_number}")
        else:
            print("Account Not Created")
    
    def make_loan_repayment(self):
        loan_account_number=input("Loan Account Number")
        amount=float(input("Amount"))
        cursor=self.loanTransaction.loan_repayment(loan_account_number,amount)
        if(cursor):
            print("Transaction Completed!")
        else:
            print("Transaction Failed")
    
    def check_loan_details(self):
        loan_account_number=input("Loan Account Number")
        cursor=self.loan.loan_details(loan_account_number)
        if(cursor):
           print("Account details fetched successfully")
        else:
            print("Account Not Exist")
    
    def view_payment(self):
        loan_id=input("Loan id: ")
        cursor=self.loanTransaction.view_payment_history(loan_id)
        if(cursor):
            print("Payment Details fetched successfully")
        else:
            print("Account does not exist")
    
    def view_all_loans(self):
        customer_id=int(input("Customer_id"))
        cursor=self.loan.get_all_loans(customer_id)
        if(cursor):
            print("All loans fetched successfully")
        else:
            print("No loans taken")
    
    def check_overdue_loans(self):
        loan_account_number=input("Loan Account Number")
        cursor=self.loan.check_overdue_balance(loan_account_number)
        if(cursor):
            print("Overdue Amount: ",cursor[0]['current_amount'])
        else:
            print("Account does not exist")
            
    def control(self):
        self.display_menu()
        choice=int(input("Enter Choice"))
        if(choice==1):
            self.take_loan()
        elif(choice==2):
            self.make_loan_repayment()
        elif(choice==3):
            self.check_loan_details()
        elif(choice==4):
            self.view_payment()
        elif(choice==5):
            self.view_all_loans()
        elif(choice==6):
            self.check_overdue_loans()
        else:
            print("Invalid Choice")
            
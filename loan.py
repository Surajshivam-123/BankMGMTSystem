from database.connection import Database
import random

class Loan:
    
    def __init__(self,db:Database):
        self.db=db
        
    def generate_account_number(self):#unique account number
        query="SELECT loan_account_number FROM loan_details;"
        result=self.db.fetch_query(query)
        num=''.join([str(random.randint(0,9)) for _ in range(12)])
        flag=False
        if(result):
            flag=True
        while(flag or ({"loan_account_number":num} in result) ):
            num=''.join([str(random.randint(0,9)) for _ in range(12)])
            flag=False
        return num
    
    def create_loan_account(self,customer_id,loan_type,loan_purpose,principal_amount,loan_duration,interest_rate,collateral_type="N/A",status='Active'):
        loan_account_number=self.generate_account_number()
        query="INSERT INTO Loan_Details(customer_id,loan_type,loan_purpose,principal_amount,loan_duration,interest_rate,collateral_type,status,loan_account_number) VALUE(%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        params=(customer_id,loan_type,loan_purpose,principal_amount,loan_duration,interest_rate,collateral_type,status,loan_account_number)
        cursor=self.db.execute_query(query,params)
        if(cursor):
            return loan_account_number
        else:
            print("Failed to create loan account")
            return None
        
    def loan_details(self,loan_account_number):
        query="SELECT * from loan_details where loan_account_number=%s"
        cursor=self.db.fetch_query(query,(loan_account_number,))
        if(cursor):
            print(f"Loan Details of Loan Account Number: {loan_account_number}")
            print(f"loan_id: {cursor[0]['loan_id']}")
            print(f"loan_type: {cursor[0]['loan_type']}")
            print(f"loan_purpose: {cursor[0]['loan_purpose']}")
            print(f"approval_date: {cursor[0]['approval_date']}")
            print(f"Disbursement_date: {cursor[0]['Disbursement_date']}")
            print(f"principal_amount: {cursor[0]['principal_amount']}")
            print(f"loan_purpose: {cursor[0]['loan_purpose']}")
            print(f"Outstanding Amount: {cursor[0]['current_amount']}")
            print(f"loan_duration: {cursor[0]['loan_duration']}")
            print(f"maturity_date: {cursor[0]['maturity_date']}")
            print(f"intereset_rate: {cursor[0]['interest_rate']}")
            print(f"collateral_type: {cursor[0]['collateral_type']}")
            print(f"status: {cursor[0]['status']}")
            return cursor
        return None
            
    
    def get_all_loans(self,customer_id):
            query="SELECT * from loan_details where customer_id=%s"
            cursor=self.db.fetch_query(query,(customer_id,))
            if(cursor):
                for loan in cursor:
                    print(f"Loan_Type: {loan['loan_type']}")
                    print(f"principal_amount: {loan['principal_amount']}")
                    print(f"Outstanding Amount: {loan['current_amount']}")
                    return cursor
            return None
                
    def change_interest_rate(self,loan_type,new_interest_rate):
        query="UPDATE loan_details SET interest_rate=%s WHERE loan_type=%s"
        params=(new_interest_rate,loan_type)
        cursor=self.db.execute_query(query,params)
        if(cursor):
            print("Interest Rate Updated")
        else:
            print("Failed to Upadate")
            
    def check_overdue_balance(self,loan_account_number):
        query="SELECT current_amount FROM loan_details WHERE loan_account_number=%s"
        cursor=self.db.fetch_query(query,(loan_account_number,))
        return cursor
            


    
    
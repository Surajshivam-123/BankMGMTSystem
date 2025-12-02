from database.connection import Database

class LoanTransaction:
    
    def __init__(self,db:Database):
        self.db=db
    
    def loan_repayment(self,loan_account_number,amount):
        query="SELECT current_amount,loan_id FROM loan_details WHERE loan_account_number=%s"
        account=self.db.fetch_query(query,(loan_account_number,))
        if(not account):
            print("Account does not Exist")
            return None
        current_amount=float(account[0]["current_amount"])
        loan_id=account[0]["loan_id"]
        if(current_amount<amount):
            print("Your due amount is less than what are you paying")
            return None
        new_amount=current_amount-amount
        
        #update into database
        update_query="UPDATE loan_details SET current_amount=%s WHERE loan_id=%s"
        params=(new_amount,loan_id)
        res=self.db.execute_query(update_query,params)
        if(not res):
            print("Failed to Update into database")
            return None
        
        #keep record in loan transaction
        record_query="INSERT INTO Loan_transactions(loan_id,transaction_type,amount,balance_after,description) VALUES(%s,%s,%s,%s,%s)"
        params=(loan_id,"Repayment",amount,new_amount,"Transaction success")
        record=self.db.execute_query(record_query,params)
        return record
        
    def view_payment_history(self,loan_id):
        query="SELECT * FROM Loan_transactions WHERE loan_id=%s"
        cursor=self.db.fetch_query(query,(loan_id,))
        if(cursor):
            for trans in cursor:
                print(f"transaction_id: {trans['transaction_id']}")
                print(f"transaction_type: {trans['transaction_type']}")
                print(f"amount: {trans['amount']}")
                print(f"balance_after:{trans['balance_after']}")
                return cursor
        return None
        
              
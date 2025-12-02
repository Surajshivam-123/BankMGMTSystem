from database.connection import Database

class Transaction:
    def __init__(self,db:Database):
        self.db=db
        
    def deposit(self,account_number,amount,description="Deposit"):
        account_query="SELECT account_id,balance FROM accounts WHERE account_number=%s"
        account=self.db.fetch_query(account_query,(account_number,))
        if not account:
            return False , "Account not found"
        account_id=account[0]['account_id']
        current_balance=float(account[0]['balance'])
        new_balance=current_balance+amount
        #update balance
        update_query="UPDATE accounts SET balance=%s WHERE account_id=%s"
        self.db.execute_query(update_query,(new_balance,account_id))
        
        #keep record of transaction
        record_query="INSERT INTO transactions(account_id,transaction_type, amount,balance_after,description) VALUES(%s,%s,%s,%s,%s)"
        params=(account_id,"Deposit",amount,new_balance,description)
        cursor=self.db.execute_query(record_query,params)
        if(cursor):
            return True,f"Amount ₹{amount} Deposited Successfully, New Balance ₹{new_balance}"
        else:
            return False,f"Not Deposited!"
    
    def withdraw(self,account_number,amount,description="Withdrawl"):
        account_query="SELECT account_id,balance FROM accounts WHERE account_number=%s"
        account=self.db.fetch_query(account_query,(account_number,))
        if not account:
            print("Account does not exist")
            return None
        account_id=account[0]['account_id']
        balance=float(account[0]['balance'])
        if(balance<amount):
            print("Insufficient Balance")
            return None
        new_balance=balance-amount
        
        #update balance
        update_query="UPDATE accounts SET balance=%s WHERE account_id=%s"
        self.db.execute_query(update_query,(new_balance,account_id))
        
         #keep record of transaction
        record_query="INSERT INTO transactions(account_id,transaction_type, amount,balance_after,description) VALUES(%s,%s,%s,%s,%s)"
        params=(account_id,"Withdrawl",amount,new_balance,description)
        self.db.execute_query(record_query,params)
        return True,f"Amount ₹{amount} Withdrawn Successfully, New Balance ₹{new_balance}"
    
    def get_transaction_history(self,account_number,limit=10):
        query="SELECT T.* FROM transactions T JOIN accounts A ON T.account_id=A.account_id WHERE A.account_number =%s ORDER BY T.transaction_date DESC LIMIT %s"
        return self.db.fetch_query(query,(account_number,limit))

from database.connection import Database
import random

class Accounts:
    def __init__(self,db:Database):
        self.db=db
    def generate_account_number(self):#unique account number
        query="SELECT account_number FROM accounts;"
        result=self.db.fetch_query(query)
        flag=False
        if(not result):
            print("Empty data")
            flag=True
        num=''.join([str(random.randint(0,9)) for _ in range(12)])
        while(flag or ({"account_number":num} in result) ):
            num=''.join([str(random.randint(0,9)) for _ in range(12)])
            flag=False
        return num
    
    def create_account(self, customer_id, account_type,balance):
        account_number=self.generate_account_number()
        query="INSERT INTO accounts(customer_id,account_number,account_type,balance) VALUES(%s,%s,%s,%s)"
        params=(customer_id,account_number,account_type,balance)
        cursor=self.db.execute_query(query,params)
        if(cursor):
            return account_number
        return None
    
    def get_account(self,account_number):
        query="SELECT * FROM accounts WHERE account_number=%s"
        result=self.db.fetch_query(query,(account_number,))
        return result[0] if result else None # result contain list containing tuples
    
    def get_customer_accounts(self,customer_id):
        query="SELECT * FROM accounts WHERE customer_id=%s"
        result=self.db.fetch_query(query,(customer_id))
        return result[0] if result else None
    
    def update_balance(self,account_number,new_balance):
        query="UPDATE accounts SET balance=%s WHERE account_number=%s" 
        params=(account_number,new_balance)
        result=self.db.execute_query(query,params)
        return result
    
    def close_account(self,account_number):
        query="UPDATE accounts SET status='Closed' WHERE account_number=%s"
        result=self.db.execute_query(query,(account_number,))
        return result
        
    
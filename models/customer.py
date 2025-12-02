from database.connection import Database

class Customer:
    def __init__(self,db:Database):
        self.db=db
        
    def add_customer(self, first_name,last_name,email,phone,address,dob):
        query="INSERT INTO customers(first_name,last_name,email,phone,address,dob) VALUES(%s,%s,%s,%s,%s,%s)"
        params=(first_name,last_name,email,phone,address,dob)
        cursor=self.db.execute_query(query,params)
        if(cursor):
            return cursor.lastrowid
        return None
    
    def get_customer(self,customer_id):
        query="SELECT * FROM customers WHERE customer_id=%s"
        result=self.db.fetch_query(query,(customer_id,))
        return result[0] if result else None
    
    def get_all_customer(self):
        query="SELECT * FROM customers ORDER BY customer_id"
        result=self.db.fetch_query(query)
        return result if result else None
    
    def update_customer(self,customer_id,**kwargs):
        fields=[f"{key} = %s" for key in kwargs.keys()]#list containing string
        fields=','.join(fields)
        query="UPDATE customers SET {fields} WHERE customer_id=%s" 
        params=tuple(kwargs.values())+(customer_id,)
        result=self.db.execute_query(query,params)
        return result
    
    def delete_customer(self,customer_id):
        query="DELETE FROM customers WHERE customer_id=%s"
        result=self.db.execute_query(query,(customer_id,))
        return result
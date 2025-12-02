from mysql.connector import Error
import mysql.connector
import time
from config import DB_CONFIG

class Database:
    def __init__(self):
        self.connection=None
        
    def isConnected(self):
        if(self.connection and self.connection.is_connected()):
            return True
        return False
    
    def connect(self):
        try:
            self.connection=mysql.connector.connect(**DB_CONFIG)
            if (self.isConnected()):
                print("Successfully connected to MYSQL database")
                return self.connection
        except Error as e:
            print(f"Error while connecting to MYSQL:{e}")
            return None
        
    def disconnect(self):
        if (self.isConnected()):
            self.connection.close()
            print("MYSQL conenction closed")
            
    def execute_query(self,query,params=None):
        if (self.isConnected()):
            print("MYSQL is conencted")
        else:
            print("Not Connected")
            return None
        cursor=self.connection.cursor()
        try:
            if params:
                cursor.execute(query,params)#params or value in the form of tuple
            else:
                cursor.excute(query)
            self.connection.commit()
            return cursor
        except Error as e:
                print(f"Error in Executing query{e}")
                return None
            
    def fetch_query(self,query,params=None):
        if (self.isConnected()):
            cursor=self.connection.cursor(dictionary=True)#output will come in the form of dictionary
            try:
                if params:
                    cursor.execute(query,params)
                else:
                    cursor.execute(query)
                return cursor.fetchall()
            except Error as e:
                print(f"Error while fetching wuery{e}")
                return None
        

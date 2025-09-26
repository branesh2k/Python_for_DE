from loguru import logger
import mysql.connector



class MySQLConnection:
    def __init__(self,config):
        self.config = config
        self.conn = None

    def connect(self):
        try:
            self.conn = mysql.connector.connect(user= self.config['mysql_db']['user'],
                                           host= self.config['mysql_db']['host'],
                                           password= self.config['mysql_db']['password'],
                                           database= self.config['mysql_db']['database'])
            logger.info(f"Connection to Mysql : {self.config['mysql_db']['database']} successful")
        except Exception as e:
            print(e)
            raise e
        return self.conn
    
    def close(self):
        if self.conn.is_connected():
            self.conn.close()
            logger.info(f"Connection to MySQL database: {self.config['mysql_db']['database']} is closed")

class MySQLCRUD:
    def __init__(self,db_connection):
        self.conn = db_connection

    def insert_into_db(self,query):
        try:
            with self.conn.cursor() as cur:
                cur.execute(query)
                
        except Exception as e:
            logger.info(e)

        finally:
            self.conn.commit()
    
    def read_from_db(self,query):
        try:
            with self.conn.cursor() as cur:
                cur.execute(query)
                return cur.fetchall()
        
        except Exception as e:
            logger.info(e)
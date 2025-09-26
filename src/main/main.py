import configparser
from src.main.databases.my_sql_connector import *
from src.main.encrypt_decrypt.encrypt_decrypt import decrypt

config = configparser.ConfigParser()
config.read(r"C:\Users\branesh\Python_for_DE\src\resources\config_file.ini")
config.set('mysql_db','password',decrypt(config['mysql_db']['password']))

def main():
    mysql_db_connection = MySQLConnection(config)
    mysql_db_connection.connect()

    crud_obj = MySQLCRUD(mysql_db_connection.conn)
    read_query = "SELECT * FROM labours;"
    res = crud_obj.read_from_db(read_query)
    print(res)
    mysql_db_connection.close()

if __name__ == '__main__':
    main()
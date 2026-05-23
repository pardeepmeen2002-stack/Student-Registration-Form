import mysql.connector as mysql


class MYSQL:
    def __init__(self, host, user, password):
        self.host = host
        self.user = user
        self.password = password
        
    def get_connection(self):
        try:
            return mysql.connect(
                host = self.host,
                user = self.user,
                password = self.password
            )
        except Exception as e:
            return f"Error : {e}"
        

class MYSQL_DB(MYSQL):
    def create_db(self):
        try:
            connection = self.get_connection()
            try:
                cursor = connection.cursor()
                try:
                    cursor.execute("CREATE DATABASE IF NOT EXISTS REGESTRATION_FORM")
                except Exception as e:
                    return f"Error : {e}"
            except Exception as e:
                    return f"Error : {e}"
        except Exception as e:
                    return f"Error : {e}"
        finally:
            cursor.close()
            connection.close()
        

    def create_table(self):
        try:
            connection = self.get_connection()
            try:
                cursor = connection.cursor()
                try:
                    cursor.execute("USE REGESTRATION_FORM")
                    try:
                        cursor.execute("CREATE TABLE IF NOT EXISTS STUDENT (ID INT PRIMARY KEY AUTO_INCREMENT, NAME VARCHAR(30), AGE INT, GENDER VARCHAR(20))")
                    except Exception as e:
                        return f"Error : {e}"
                except Exception as e:
                    return f"Error : {e}"
            except Exception as e:
                    return f"Error : {e}"
        except Exception as e:
                    return f"Error : {e}"             
        finally:
            cursor.close()
            connection.close()

    def insert_value(self, name, age, gender):
        try:
            connection = self.get_connection()
            try:
                cursor = connection.cursor()
                try:
                    cursor.execute("USE REGESTRATION_FORM")
                    try:
                        cursor.execute("INSERT INTO STUDENT (NAME, AGE, GENDER) VALUES (%s, %s, %s)", (name, age, gender))
                    except Exception as e:
                        return f"Error : {e}"
                except Exception as e:
                    return f"Error : {e}"
            except Exception as e:
                    return f"Error : {e}"
        except Exception as e:
                    return f"Error : {e}"
        finally:
            connection.commit()
            cursor.close()
            connection.close()
        pass
    
        
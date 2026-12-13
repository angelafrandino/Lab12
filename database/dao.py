from database.DB_connect import DBConnect
from model.rotta import Rotta
from model.magazzino import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_rotte_fino_anno(anno: int):
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM rotta WHERE anno <= %s"
        cursor.execute(query, (anno,))

        for row in cursor:
            result.append(Rotta(**row))
        cursor.close()
        conn.close()
        return result


    @staticmethod
    def get_all_magazzini():
        conn = DBConnect.get_connection()
        result = []
        if conn is None:
            return result

        cursor = conn.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)

        for row in cursor:
            result.append(Magazzino(**row))
        cursor.close()
        conn.close()
        return result


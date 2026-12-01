from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:

    @staticmethod
    def get_all_filiali():
        cnx=DBConnect.get_connection()
        result=[]

        if cnx==None:
            print("Errore connessione DB")
            return None

        cursor=cnx.cursor(dictionary=True)
        query=""" SELECT * FROM filiale """

        try:
            cursor.execute(query)
            for row in cursor:
                filiale=Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                    latitudine=row["latitudine"],
                    longitudine=row["longitudine"]
                )
                result.append(filiale)
        except Exception as e:
            print(e)
            result=None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_all_collegamenti():
        cnx=DBConnect.get_connection()
        result=[]

        if cnx==None:
            print("Errore connessione DB")
            return None

        cursor=cnx.cursor(dictionary=True)
        query="""
            SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1,
                   GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2,
                   SUM(importo) / COUNT(*) AS importo_medio
            FROM bonifico
            WHERE id_filiale_origine != id_filiale_destinazione
            GROUP BY f1, f2
        """

        try:
            cursor.execute(query)
            for row in cursor:
                result.append((row["f1"], row["f2"], float(row["importo_medio"])))
        except Exception as e:
            print(e)
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result
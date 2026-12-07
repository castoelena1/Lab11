from database.DB_connect import DBConnect
from model.connessioni import Connessione
from model.stazioni import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_stazioni(year):

        conn = DBConnect.get_connection()

        stazioni = {}
        cursor = conn.cursor(dictionary=True)

        query = """ 
                SELECT DISTINCT s.id, s.nome, s.localita , s.altitudine , s.binari , s.attiva 
                FROM stazione s , tratta t 
                WHERE t.anno <= %s and (s.id = t.id_stazione1 or s.id = t.id_stazione2)
                ORDER BY s.nome
                """
        cursor.execute(query, (year,))

        for row in cursor:
            if stazioni.get(row['id']) is None:
                stazioni[row['id']] = Stazione(**row)

        cursor.close()
        conn.close()
        return stazioni

    @staticmethod
    def get_connessioni(stazioni, year):

        conn = DBConnect.get_connection()
        connessioni = {}

        cursor = conn.cursor(dictionary=True)
        query = """ 
                SELECT id_stazione1, id_stazione2, distanza, tipo, durata
                FROM tratta 
                WHERE anno <= %s 
                """
        cursor.execute(query, (year,))
        for row in cursor:
            s1 = stazioni.get(row['id_stazione1'])
            s2 = stazioni.get(row['id_stazione2'])

            if s1 is not None and s2 is not None and (s1, s2) not in connessioni:
                connessioni[s1, s2] = Connessione(s1, s2, row["distanza"], row["tipo"], row["durata"])

        cursor.close()
        conn.close()
        return connessioni

    @staticmethod
    def get_connessioni_lista(stazioni, year):

        conn = DBConnect.get_connection()
        connessioni = []
        cursor = conn.cursor(dictionary=True)

        query = """ 
                SELECT id_stazione1, id_stazione2, distanza, tipo, durata
                FROM tratta
                WHERE anno <= %s 
                """

        cursor.execute(query, (year,))
        for row in cursor:
            s1 = stazioni.get(row['id_stazione1'])
            s2 = stazioni.get(row['id_stazione2'])
            if s1 is not None and s2 is not None:
                connessioni.append((s1, s2, row["distanza"], row["tipo"], row["durata"]))

        cursor.close()
        conn.close()
        return connessioni
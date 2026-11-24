from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_filiali() -> list[Filiale] | None:
        """
        Restituisce tutti i parchi
        :return: lista di tutti i Parchi
        """
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT """
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    nome=row["nome"]
                )
                result.append(parco)
        except Exception as e:
            print(f"Errore durante la query get_parchi: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

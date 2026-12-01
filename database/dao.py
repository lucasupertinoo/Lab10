from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamenti import Collegamenti

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_filiali() -> list[Filiale] | None:

        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT id, codice, nome, citta, provincia FROM filiale """
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id=row["id"],
                    codice=row["codice"],
                    nome=row["nome"],
                    citta=row["citta"],
                    provincia=row["provincia"],
                )
                result.append(filiale)
        except Exception as e:
            print(f"Errore durante la query get_parchi: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_bonifici() -> list[Collegamenti] | None:

        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """ SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS filiale_1,     
                           GREATEST(id_filiale_origine, id_filiale_destinazione) AS filiale_2, 
                           SUM(importo) AS totale, COUNT(id) AS ids
                    FROM bonifico
                    GROUP BY LEAST(id_filiale_origine, id_filiale_destinazione),
                             GREATEST(id_filiale_origine, id_filiale_destinazione)                      
                    """
        # Mi assicuro con LEAST e GREATEST che vengano prese entrambe le coppie di filiali sia A->B che B->A

        # Se avessi voluto prendere solo una direzione, in query in cui ad esempio devo contare delle collabs tra A e B
        # Ma prendere sia A->B che B->A sarebbe come contare due volte la stessa collab, metto nel where una condizione
        # non di = ma di < o >.

        try:
            cursor.execute(query)
            for row in cursor:
                collegamento = Collegamenti(
                    id_filiale_origine=row["filiale_1"],
                    id_filiale_destinazione=row["filiale_2"],
                    importo=row["totale"],
                    ntransazioni=row["ids"]
                )
                result.append(collegamento)
        except Exception as e:
            print(f"Errore durante la query get_parchi: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

# Ho creato una nuova classe "Collegamenti" poichè, se avessi provato a dare a riga 65 la creazione di un oggetto
# "Bonifico" popolando solo alcuni attributi della classe e non tutti, avrei avuto un errore
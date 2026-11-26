import datetime
from dataclasses import dataclass


@dataclass
class Bonifico:
    id_filiale_origine: int
    id_filiale_destinazione: int
    importo: float
    ntransazioni: int

    def __eq__(self, other):
        return (isinstance(other, Bonifico) and self.id_filiale_origine == other.id_filiale_origine
                                            and self.id_filiale_destinazione == other.id_filiale_destinazione
                                            and self.importo == other.importo and self.ntransazioni == other.ntransazioni)

    def __str__(self):
        return f"{self.id_filiale_origine}"

    def __repr__(self):
        return f"{self.id_filiale_origine}"

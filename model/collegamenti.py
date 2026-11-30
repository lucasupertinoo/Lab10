from dataclasses import dataclass
# Aggiungo questa classe per caricarmi tutti i collegamenti ed avere oggetti utili senza modificare le altre
# classi che magari hanno dei dati di troppo

@dataclass
class Collegamenti:
    id_filiale_origine: int
    id_filiale_destinazione: int
    importo: float
    ntransazioni: int

    def __eq__(self, other):
        return isinstance(other, Collegamenti) and self.id_filiale_origine == other.id_filiale_origine and self.id_filiale_destinazione == other.id_filiale_destinazione

    def __str__(self):
        return f"{self.id_filiale_origine} - {self.id_filiale_destinazione}"

    def __repr__(self):
        return f"{self.id_filiale_origine} - {self.id_filiale_destinazione}"
from dataclasses import dataclass
from datetime import timedelta


@dataclass
class Rotta:
    id: int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza: float
    tipo_strada: str
    durata: timedelta
    anno: int

    def get_peso(self) -> float:
        fattori = {
            'autostrada': 1.0,
            'statale': 1.5,
            'sterrata': 2.0
        }
        return float(self.distanza) * fattori[self.tipo_strada]

    def __eq__(self, other):
        return isinstance(other, Rotta) and self.id == other.id

    def __hash__(self):
        return hash(self.id)
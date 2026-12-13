import networkx as nx
from database.dao import DAO
from model.rotta import Rotta
from model.magazzino import Magazzino

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""

        self.graph = nx.Graph()
        self._magazzini = DAO.get_all_magazzini()
        self._id_map = {m.id: m for m in self._magazzini}
        self._best_path = []
        self._best_cost = float("inf")

#PRIMA PARTE
    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.graph.clear()
        rotte = DAO.get_rotte_fino_anno(year)
        for r in rotte:
            magaz1 = self._id_map[r.id_magazzino1]
            magaz2 = self._id_map[r.id_magazzino2]
            self.graph.add_edge(magaz1, magaz2, weight=r.get_peso())


    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = []
        for u, v, d in self.graph.edges(data=True):
            pesi.append(d["weight"])
        if not pesi:
            return 0.0, 0.0
        return min(pesi), max(pesi)


    def count_edges_by_threshold(self, soglia: float):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        minori = 0
        maggiori = 0
        for u, v, d in self.graph.edges(data=True):
            if d["weight"] < soglia:
                minori += 1
            elif d["weight"] > soglia:
                maggiori += 1
        return minori, maggiori

# SECONDA PARTE
    """Implementare la parte di ricerca del cammino minimo"""


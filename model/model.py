import networkx as nx
from database.dao import DAO
from itertools import combinations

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

    def get_cammino_minimo(self, soglia: float):
        """testo sia Metodi NetworkX sia Algoritmo Ricorsivo """
        path_nx, cost_nx = self.get_cammino_minimo_nx(soglia)
        path_rec, cost_rec = self.get_cammino_minimo_ricorsivo(soglia)

        return path_rec, cost_rec   #(o return path_nx, cost_nx)

    def get_cammino_minimo_nx(self, soglia: float):

        sub = nx.Graph()    #creo nuovo grafo
        for u, v, d in self.graph.edges(data=True):
            if d["weight"] > soglia:        #con solo archi con peso > soglia
                sub.add_edge(u, v, weight=d["weight"])

        best_path = []
        best_cost = float("inf")


        for u, v in combinations(sub.nodes, 2): #posso usare combinations perche il grafo non è oreintato: u->v = v->u
            try:
                for path in nx.shortest_simple_paths(sub, u, v, weight="weight"):
                    if len(path) >= 3:
                        cost = nx.path_weight(sub, path, weight="weight")
                        if cost < best_cost:
                            best_cost = cost
                            best_path = path
                        break
            except nx.NetworkXNoPath:
                continue

        return best_path, best_cost

    def get_cammino_minimo_ricorsivo(self, soglia: float):
        self._best_path = []
        self._best_cost = float("inf")

        for nodo in self.graph.nodes:
            self.ricorsione([nodo], 0.0, soglia)

        return self._best_path, self._best_cost

    def ricorsione(self, parziale, costo_corrente, soglia):

        if costo_corrente >= self._best_cost:
            return

        if len(parziale) >= 3:
            self._best_cost = costo_corrente
            self._best_path = list(parziale)      #devo creare una copia perche il successivo parziale.pop() svuoterebbe anche best_path
            return

        ultimo = parziale[-1]
        for vicino in self.graph.neighbors(ultimo):
            peso = self.graph[ultimo][vicino]["weight"]
            if peso > soglia and vicino not in parziale:
                parziale.append(vicino)
                self.ricorsione(parziale, costo_corrente + peso, soglia)
                parziale.pop()

        """guardo il vicino dell'ultimo nodo inserito, se arco ha peso>soglia e il vicino non è nel percorso
        lo aggiungo, scendo in ricorsione e infine lo tolgo (pop()) per provare gli altri vicini"""
from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        filiali = DAO.get_filiali()
        bonifici = DAO.get_bonifici()
        self.G.clear()

        if bonifici is None or filiali is None:
            return

        mappa_filiali = {}
        for filiale in filiali:
            mappa_filiali[filiale.id] = filiale
            if filiale not in self.G:
                self.G.add_node(filiale)

        for bonifico in bonifici:
            if bonifico.ntransazioni:
                media = bonifico.importo / bonifico.ntransazioni
                if media >= threshold:
                    f1 = mappa_filiali.get(bonifico.id_filiale_origine)
                    f2 = mappa_filiali.get(bonifico.id_filiale_destinazione)
                    if f1 is not None and f2 is not None:
                        self.G.add_edge(f1, f2, media=media)


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        num_archi = self.G.number_of_edges()
        return num_archi

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        num_nodi = self.G.number_of_nodes()
        return num_nodi

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))

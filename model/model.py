from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph() # Grafo semplice (non orientato) vuoto

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        filiali = DAO.get_filiali()     # Prendo dal DAO il materiale per nodi e archi
        bonifici = DAO.get_bonifici()
        self.G.clear()  # Prima cosa pulisco il grafo

        if bonifici is None or filiali is None:
            return  # Se non trovo filiali o bonifici mi fermo

        mappa_filiali = {}
        for filiale in filiali:
            mappa_filiali[filiale.id] = filiale
            if filiale not in self.G:
                self.G.add_node(filiale)
        # Mi faccio la mappa delle filiali che è un dizionario: ogni filiale è identificata dall'ID che viene ripetuto
        # anche come parte del valore corrispondente. Se la filiale non è nel grafo la aggiungo come nodo

        for bonifico in bonifici:
            if bonifico.ntransazioni:
                media = bonifico.importo / bonifico.ntransazioni
                if media >= threshold:
                    f1 = mappa_filiali.get(bonifico.id_filiale_origine)
                    f2 = mappa_filiali.get(bonifico.id_filiale_destinazione)
                    if f1 is not None and f2 is not None:
                        self.G.add_edge(f1, f2, media=media)
        # Se ho transazioni non 0 o non None calcolo la media e se è sopra la soglia prendo i due id e aggiungo
        # un arco tra essi con la media come peso. Quando metto il peso nel grafo devo sempre dargli un nome tipo "media = media".


    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        num_archi = self.G.number_of_edges()    # Metodo predefinito di nx
        return num_archi

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        num_nodi = self.G.number_of_nodes()     # Metodo predefinito di nx
        return num_nodi

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # Restituisce la lista degli archi come tuple (nodo1, nodo2, {'media': valore})
        # data = True mi prende anche gli attributi degli archi tra cui i pesi
        return list(self.G.edges(data=True))

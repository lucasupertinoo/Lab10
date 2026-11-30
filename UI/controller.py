import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view   # Il riferimento alla view fa sì che le funzioni del controller che influiscono sulla view (quelle con self , e)
                            # Riescano a richiamare subito la funzione su cui lavorare con i rispettivi parametri senza metterglieli tra () dopo self, e
        self._model = model

    # In partenza questa è l'unica funzione che viene chiamata dalla view
    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        importo = self._view.importo_medio_minimo.value # Per prelevare il valore del textfield che è sempre una stringa
                                                        # metto .value
        try:
            value = float(importo)
        except ValueError:
            self._view.show_alert("Inserisci un numero intero")
            return

        self._view.lista_visualizzazione.controls.append(self._model.get_num_edges())
        self._view.lista_visualizzazione.controls.append(self._model.get_num_nodes())
        self._view.lista_visualizzazione.controls.append(self._model.get_all_edges())

import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        valore=self._view.importo_medio_minimo.value

        if valore==None or valore=="":
            self._view.show_alert("Inserire importo")
            return

        try:
            soglia=float(valore.replace(",", "."))
        except Exception:
            self._view.show_alert("Valore non valido")
            return

        if soglia<0:
            self._view.show_alert("Inserire un valore positivo")
            return

        self._model.costruisci_grafo(soglia)

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Filiali: {self._model.get_num_nodes()}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Collegamenti: {self._model.get_num_edges()}")
        )

        for (u, v, data) in self._model.get_all_edges():
            peso = round(data["weight"], 2)
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{u} - {v}: {peso} €")
            )

        self._view.update()

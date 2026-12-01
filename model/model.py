from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._id_map = {}

    def costruisci_grafo(self, threshold):
        self.G.clear()
        self._id_map={}

        self._nodes=DAO.get_all_filiali()
        if self._nodes!=None:
            for f in self._nodes:
                self._id_map[f.id]=f
                self.G.add_node(f)

        self._edges=DAO.get_all_collegamenti()
        if self._edges!=None:
            for (id1, id2, media) in self._edges:
                if media>=threshold:
                    u=self._id_map[id1]
                    v=self._id_map[id2]
                    self.G.add_edge(u, v, weight=media)

    def get_num_edges(self):
        return self.G.number_of_edges()

    def get_num_nodes(self):
        return self.G.number_of_nodes()

    def get_all_edges(self):
        return self.G.edges(data=True)

"""
topology.py
-----------
Modelo que almacena la topologia de la red como un grafo.

La topologia se guarda usando una lista de adyacencia:

{
    "R1": {"R2": 10, "R3": 5},
    "R2": {"R1": 10},
    "R3": {"R1": 5}
}
"""


class Topology:
    def __init__(self):
        self.routers = {}
        self.adjacency = {}

    def add_router(self, router):
        self.routers[router.router_id] = router

        if router.router_id not in self.adjacency:
            self.adjacency[router.router_id] = {}

    def has_router(self, router_id):
        return router_id in self.routers

    def get_router(self, router_id):
        return self.routers.get(router_id)

    def list_routers(self):
        return list(self.routers.values())

    def add_link(self, link):
        source = link.source_router
        destination = link.destination_router
        cost = link.cost

        if source not in self.adjacency:
            self.adjacency[source] = {}

        if destination not in self.adjacency:
            self.adjacency[destination] = {}

        self.adjacency[source][destination] = cost
        self.adjacency[destination][source] = cost

    def get_neighbors(self, router_id):
        return self.adjacency.get(router_id, {})

    def get_link_cost(self, router_a, router_b):
        if router_a not in self.adjacency:
            return None

        return self.adjacency[router_a].get(router_b)

    def to_dict(self):
        return {
            "routers": {
                router_id: router.to_dict()
                for router_id, router in self.routers.items()
            },
            "adjacency": self.adjacency
        }
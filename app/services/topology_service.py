"""
topology_service.py
-------------------
Servicio que procesa mensajes validos y actualiza la topologia.
"""

from app.models.link import Link
from app.models.router import Router
from app.models.topology import Topology


class TopologyService:
    def __init__(self):
        self.topology = Topology()

    def register_router(self, message):
        router = Router(
            message["router_id"],
            message["ip"],
            message["port"]
        )

        self.topology.add_router(router)
        return router

    def update_topology(self, message):
        router_id = message["router_id"]

        if router_id not in self.topology.adjacency:
            self.topology.adjacency[router_id] = {}

        for neighbor in message["neighbors"]:
            link = Link(
                router_id,
                neighbor["neighbor_id"],
                neighbor["cost"]
            )

            self.topology.add_link(link)

        return self.topology

    def get_topology(self):
        return self.topology

    def print_topology(self):
        print("\nTOPOLOGIA ACTUAL")
        print("----------------")

        for router_id, neighbors in self.topology.adjacency.items():
            print(router_id, "->", neighbors)
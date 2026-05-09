"""
link.py
-------
Modelo que representa un enlace entre dos routers.
"""


class Link:
    def __init__(self, source_router, destination_router, cost):
        if cost < 0:
            raise ValueError("El costo del enlace no puede ser negativo")

        self.source_router = source_router
        self.destination_router = destination_router
        self.cost = cost

    def to_dict(self):
        return {
            "source_router": self.source_router,
            "destination_router": self.destination_router,
            "cost": self.cost
        }
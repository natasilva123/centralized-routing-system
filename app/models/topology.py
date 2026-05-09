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

Relacionado con:
- FR-03: el controlador debe almacenar la topologia.
- FR-08: actualizacion de costos de enlace.
- NFR-06: soportar al menos 4 routers.

Responsable: Natalia Silva (T-04, Sprint 1)
"""


class Topology:
    def __init__(self):
        self.routers = {}      # {router_id: Router}
        self.adjacency = {}    # {router_id: {vecino_id: costo}}

    # CREATE - Agregar router
    def add_router(self, router):
        self.routers[router.router_id] = router
        if router.router_id not in self.adjacency:
            self.adjacency[router.router_id] = {}

    # DELETE - Quitar router y todos sus enlaces
    def remove_router(self, router_id):
        if router_id not in self.routers:
            return

        # Quitar enlaces hacia este router desde sus vecinos
        for neighbor in list(self.adjacency.get(router_id, {}).keys()):
            self.adjacency[neighbor].pop(router_id, None)

        # Quitar el nodo
        self.adjacency.pop(router_id, None)
        self.routers.pop(router_id, None)

    # READ - Verificar si un router existe
    def has_router(self, router_id):
        return router_id in self.routers

    # READ - Obtener un router por ID
    def get_router(self, router_id):
        return self.routers.get(router_id)

    # READ - Listar todos los routers
    def list_routers(self):
        return list(self.routers.values())

    # READ - Cantidad de routers
    def size(self):
        return len(self.routers)

    # READ - True si no hay routers
    def is_empty(self):
        return len(self.routers) == 0

    # CREATE - Agregar enlace bidireccional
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

    # UPDATE - Cambiar el costo de un enlace existente (FR-08)
    def update_link_cost(self, router_a, router_b, new_cost):
        if new_cost < 0:
            raise ValueError("El costo no puede ser negativo")

        if router_a not in self.adjacency:
            self.adjacency[router_a] = {}
        if router_b not in self.adjacency:
            self.adjacency[router_b] = {}

        self.adjacency[router_a][router_b] = new_cost
        self.adjacency[router_b][router_a] = new_cost

    # READ - Vecinos de un router
    def get_neighbors(self, router_id):
        return self.adjacency.get(router_id, {})

    # READ - Costo de un enlace
    def get_link_cost(self, router_a, router_b):
        if router_a not in self.adjacency:
            return None
        return self.adjacency[router_a].get(router_b)

    # Serializacion a diccionario (para JSON)
    def to_dict(self):
        return {
            "routers": {
                router_id: router.to_dict()
                for router_id, router in self.routers.items()
            },
            "adjacency": self.adjacency
        }
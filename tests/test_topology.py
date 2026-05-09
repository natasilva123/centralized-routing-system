"""
test_topology.py
----------------
Pruebas unitarias para el modelo Topology (FR-03).

Verifica que la estructura de adyacencia funciona correctamente:
agregar/quitar routers, enlaces, actualizar costos, etc.

Relacionado con NFR-08 (Testabilidad).

Responsable: Natalia Silva (T-04, Sprint 1)

Ejecutar con:
    python -m unittest tests.test_topology -v
"""

import unittest
from app.models.topology import Topology
from app.models.router import Router
from app.models.link import Link


class TestTopology(unittest.TestCase):

    def setUp(self):
        # Crea una topologia vacia antes de cada test.
        self.topo = Topology()

    # ---------- ROUTERS ----------

    def test_add_router(self):
        # CASO 1: Agregar un router
        self.topo.add_router(Router("R1", "127.0.0.1", 5001))

        self.assertTrue(self.topo.has_router("R1"))
        self.assertEqual(self.topo.size(), 1)

    def test_add_router_duplicate(self):
        # CASO 2: Agregar el mismo router 2 veces no lo duplica
        self.topo.add_router(Router("R1", "127.0.0.1", 5001))
        self.topo.add_router(Router("R1", "127.0.0.1", 5001))

        self.assertEqual(self.topo.size(), 1)

    def test_get_router(self):
        # CASO 3: Recuperar router por ID
        router = Router("R1", "127.0.0.1", 5001)
        self.topo.add_router(router)

        retrieved = self.topo.get_router("R1")
        self.assertIsNotNone(retrieved)
        self.assertEqual(retrieved.router_id, "R1")

    def test_remove_router_removes_links(self):
        # CASO 4: Al quitar un router, sus enlaces tambien desaparecen
        self.topo.add_router(Router("R1", "127.0.0.1", 5001))
        self.topo.add_router(Router("R2", "127.0.0.1", 5002))
        self.topo.add_link(Link("R1", "R2", 3))

        self.topo.remove_router("R1")

        self.assertFalse(self.topo.has_router("R1"))
        self.assertEqual(self.topo.get_neighbors("R2"), {})

    def test_is_empty(self):
        # CASO 5: Topologia recien creada esta vacia
        self.assertTrue(self.topo.is_empty())

        self.topo.add_router(Router("R1", "127.0.0.1", 5001))
        self.assertFalse(self.topo.is_empty())

    # ---------- ENLACES ----------

    def test_add_link_bidirectional(self):
        # CASO 6: Un enlace agregado debe ser bidireccional
        self.topo.add_link(Link("R1", "R2", 5))

        self.assertEqual(self.topo.get_link_cost("R1", "R2"), 5)
        self.assertEqual(self.topo.get_link_cost("R2", "R1"), 5)

    def test_link_negative_cost_rejected(self):
        # CASO 7: No se permiten costos negativos
        with self.assertRaises(ValueError):
            Link("R1", "R2", -1)

    def test_update_link_cost(self):
        # CASO 8: Actualizar el costo de un enlace (FR-08)
        self.topo.add_link(Link("R1", "R2", 5))
        self.topo.update_link_cost("R1", "R2", 10)

        self.assertEqual(self.topo.get_link_cost("R1", "R2"), 10)
        self.assertEqual(self.topo.get_link_cost("R2", "R1"), 10)

    def test_get_link_cost_nonexistent(self):
        # CASO 9: Consultar enlace que no existe devuelve None
        cost = self.topo.get_link_cost("R1", "R2")
        self.assertIsNone(cost)

    def test_get_neighbors(self):
        # CASO 10: Obtener vecinos de un router
        self.topo.add_link(Link("R1", "R2", 1))
        self.topo.add_link(Link("R1", "R3", 4))

        neighbors = self.topo.get_neighbors("R1")
        self.assertEqual(neighbors, {"R2": 1, "R3": 4})

    # ---------- ESCALABILIDAD (NFR-06) ----------

    def test_supports_4_routers(self):
        # CASO 11: La topologia debe soportar 4+ routers (NFR-06)
        for i in range(1, 5):
            self.topo.add_router(Router(f"R{i}", "127.0.0.1", 5000 + i))

        self.assertEqual(self.topo.size(), 4)

    # ---------- SERIALIZACION ----------

    def test_to_dict(self):
        # CASO 12: La topologia debe poder convertirse a diccionario (para JSON)
        self.topo.add_router(Router("R1", "127.0.0.1", 5001))
        self.topo.add_router(Router("R2", "127.0.0.1", 5002))
        self.topo.add_link(Link("R1", "R2", 4))

        data = self.topo.to_dict()

        self.assertIn("routers", data)
        self.assertIn("adjacency", data)
        self.assertIn("R1", data["routers"])
        self.assertEqual(data["adjacency"]["R1"]["R2"], 4)


if __name__ == "__main__":
    unittest.main()
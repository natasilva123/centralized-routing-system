"""
router.py
---------
Modelo que representa un router registrado en el controlador.
"""

from app.utils.constants import RouterStatus


class Router:
    def __init__(self, router_id, ip, port, status=RouterStatus.ACTIVE):
        self.router_id = router_id
        self.ip = ip
        self.port = port
        self.status = status

    def to_dict(self):
        return {
            "router_id": self.router_id,
            "ip": self.ip,
            "port": self.port,
            "status": self.status
        }
"""
constants.py
------------
Constantes usadas en los mensajes del sistema.
"""


class MessageType:
    REGISTER_ROUTER = "REGISTER_ROUTER"
    TOPOLOGY_UPDATE = "TOPOLOGY_UPDATE"
    ROUTING_TABLE = "ROUTING_TABLE"
    LINK_COST_UPDATE = "LINK_COST_UPDATE"
    ACK = "ACK"
    ERROR = "ERROR"


class RouterStatus:
    ACTIVE = "active"
    INACTIVE = "inactive"


ENCODING = "utf-8"
MESSAGE_DELIMITER = b"\n"
"""
message_service.py
------------------
Servicio encargado de validar mensajes recibidos por el controlador.
"""

import ipaddress

from app.utils.constants import MessageType


class MessageService:
    def validate_message(self, message):
        if not isinstance(message, dict):
            return False, "El mensaje debe ser un diccionario JSON"

        if "type" not in message:
            return False, "El mensaje no tiene el campo 'type'"

        message_type = message["type"]

        if message_type == MessageType.REGISTER_ROUTER:
            return self.validate_register_router(message)

        if message_type == MessageType.TOPOLOGY_UPDATE:
            return self.validate_topology_update(message)

        return False, "Tipo de mensaje no soportado"

    def validate_register_router(self, message):
        required_fields = ["type", "router_id", "ip", "port"]

        for field in required_fields:
            if field not in message:
                return False, "Falta el campo obligatorio: " + field

        if not isinstance(message["router_id"], str) or message["router_id"] == "":
            return False, "router_id debe ser texto y no puede estar vacio"

        try:
            ipaddress.ip_address(message["ip"])
        except ValueError:
            return False, "La IP no tiene un formato valido"

        if not isinstance(message["port"], int):
            return False, "El puerto debe ser un numero entero"

        if message["port"] <= 0:
            return False, "El puerto debe ser mayor que cero"

        return True, "Mensaje REGISTER_ROUTER valido"

    def validate_topology_update(self, message):
        required_fields = ["type", "router_id", "neighbors"]

        for field in required_fields:
            if field not in message:
                return False, "Falta el campo obligatorio: " + field

        if not isinstance(message["router_id"], str) or message["router_id"] == "":
            return False, "router_id debe ser texto y no puede estar vacio"

        if not isinstance(message["neighbors"], list):
            return False, "neighbors debe ser una lista"

        for neighbor in message["neighbors"]:
            if not isinstance(neighbor, dict):
                return False, "Cada vecino debe ser un diccionario"

            if "neighbor_id" not in neighbor:
                return False, "Falta neighbor_id en un vecino"

            if "cost" not in neighbor:
                return False, "Falta cost en un vecino"

            if not isinstance(neighbor["neighbor_id"], str) or neighbor["neighbor_id"] == "":
                return False, "neighbor_id debe ser texto y no puede estar vacio"

            if not isinstance(neighbor["cost"], (int, float)):
                return False, "El costo debe ser numerico"

            if neighbor["cost"] < 0:
                return False, "El costo no puede ser negativo"

        return True, "Mensaje TOPOLOGY_UPDATE valido"
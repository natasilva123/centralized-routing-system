"""
test_validation.py
------------------
Pruebas simples para verificar la validacion de mensajes del Sprint 1.
"""

from app.services.message_service import MessageService
from app.utils.constants import MessageType


def test_message(message_service, message, test_name):
    print("\n" + test_name)
    print("-" * 40)

    valid, response = message_service.validate_message(message)

    print("Mensaje:", message)
    print("Valido:", valid)
    print("Respuesta:", response)


def main():
    message_service = MessageService()

    # Caso 1: mensaje correcto de registro
    valid_register_message = {
        "type": MessageType.REGISTER_ROUTER,
        "router_id": "R1",
        "ip": "127.0.0.1",
        "port": 5001
    }

    # Caso 2: registro sin IP
    register_without_ip = {
        "type": MessageType.REGISTER_ROUTER,
        "router_id": "R1",
        "port": 5001
    }

    # Caso 3: IP invalida
    register_invalid_ip = {
        "type": MessageType.REGISTER_ROUTER,
        "router_id": "R1",
        "ip": "999.999.999.999",
        "port": 5001
    }

    # Caso 4: mensaje correcto de topologia
    valid_topology_message = {
        "type": MessageType.TOPOLOGY_UPDATE,
        "router_id": "R1",
        "neighbors": [
            {"neighbor_id": "R2", "cost": 10},
            {"neighbor_id": "R3", "cost": 5}
        ]
    }

    # Caso 5: costo negativo
    topology_negative_cost = {
        "type": MessageType.TOPOLOGY_UPDATE,
        "router_id": "R1",
        "neighbors": [
            {"neighbor_id": "R2", "cost": -10}
        ]
    }

    # Caso 6: costo no numerico
    topology_text_cost = {
        "type": MessageType.TOPOLOGY_UPDATE,
        "router_id": "R1",
        "neighbors": [
            {"neighbor_id": "R2", "cost": "alto"}
        ]
    }

    # Caso 7: mensaje sin type
    message_without_type = {
        "router_id": "R1",
        "neighbors": []
    }

    test_message(message_service, valid_register_message, "CASO 1: Registro valido")
    test_message(message_service, register_without_ip, "CASO 2: Registro sin IP")
    test_message(message_service, register_invalid_ip, "CASO 3: Registro con IP invalida")
    test_message(message_service, valid_topology_message, "CASO 4: Topologia valida")
    test_message(message_service, topology_negative_cost, "CASO 5: Topologia con costo negativo")
    test_message(message_service, topology_text_cost, "CASO 6: Topologia con costo no numerico")
    test_message(message_service, message_without_type, "CASO 7: Mensaje sin type")


if __name__ == "__main__":
    main()
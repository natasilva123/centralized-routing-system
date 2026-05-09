"""
main.py
-------
Prueba inicial del Sprint 1 sin sockets.
"""

from app.dao.topology_dao import TopologyDAO
from app.services.message_service import MessageService
from app.services.topology_service import TopologyService
from app.utils.constants import MessageType


def main():
    message_service = MessageService()
    topology_service = TopologyService()
    topology_dao = TopologyDAO()

    register_message = {
        "type": MessageType.REGISTER_ROUTER,
        "router_id": "R1",
        "ip": "127.0.0.1",
        "port": 5001
    }

    valid, response = message_service.validate_message(register_message)
    print(response)

    if valid:
        topology_service.register_router(register_message)

    topology_message = {
        "type": MessageType.TOPOLOGY_UPDATE,
        "router_id": "R1",
        "neighbors": [
            {"neighbor_id": "R2", "cost": 10},
            {"neighbor_id": "R3", "cost": 5}
        ]
    }

    valid, response = message_service.validate_message(topology_message)
    print(response)

    if valid:
        topology_service.update_topology(topology_message)

    topology_service.print_topology()

    topology_dao.save_topology(topology_service.get_topology())
    print("\nTopologia guardada correctamente en app/data/topology.json")


if __name__ == "__main__":
    main()
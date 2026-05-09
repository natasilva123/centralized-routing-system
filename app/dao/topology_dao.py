"""
topology_dao.py
---------------
DAO encargado de guardar la topologia en un archivo JSON.
"""

import json
import os


class TopologyDAO:
    def __init__(self, file_path="app/data/topology.json"):
        self.file_path = file_path

    def save_topology(self, topology):
        directory = os.path.dirname(self.file_path)

        if directory != "":
            os.makedirs(directory, exist_ok=True)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(topology.to_dict(), file, indent=4)

    def load_topology(self):
        if not os.path.exists(self.file_path):
            return None

        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)
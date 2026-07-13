# skills.py
import json
import logging
from typing import List, Dict, Any

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataLoaderSkill:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def execute(self) -> List[Dict[str, Any]]:
        # Encapsula el acceso a archivos de entrada aislándolo de la lógica del agente
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                logging.info(f"[IO_SKILL] Cargando base de datos desde {self.file_path}")
                return json.load(file)
        except FileNotFoundError:
            logging.error(f"[IO_ERROR] Archivo no localizado en: {self.file_path}")
            return []

class SearchNightlifeSkill:
    def __init__(self, venues_database: List[Dict[str, Any]]):
        self._db = venues_database

    def execute(self, criteria: str) -> List[Dict[str, Any]]:
        # Algoritmo de filtrado puro y reutilizable sin dependencias conversacionales
        if not criteria or not criteria.strip():
            return []
        normalized = criteria.strip().lower()
        return [
            venue for venue in self._db
            if normalized in venue.get("name", "").lower() or 
               normalized in venue.get("category", "").lower()
        ]
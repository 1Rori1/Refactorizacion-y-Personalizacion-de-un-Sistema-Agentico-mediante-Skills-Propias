# main.py
import os
from skills import DataLoaderSkill, SearchNightlifeSkill
from agent import NightlifeGuideAgent

def main():
    # Resolución dinámica de rutas para evitar excepciones en el entorno del Coach
    root_dir = os.path.dirname(os.path.abspath(__file__))
    json_absolute_path = os.path.join(root_dir, "zonas_mvp.json")

    io_skill = DataLoaderSkill(file_path=json_absolute_path)
    raw_data = io_skill.execute()

    custom_behavior = {
        "tone": "Seguro y Sofisticado",
        "restrictions": ["filtrar_seguridad"] # Excluye automáticamente los niveles "Medio" del JSON
    }

    agente = NightlifeGuideAgent(name="NightGuide-VIP", behavior_config=custom_behavior)
    agente.register_skill("venue_search", SearchNightlifeSkill(raw_data))

    # Suite de pruebas con el nuevo set de datos
    print(agente.handle_interaction("Quiero buscar una discoteca bailable"))
    print("\n" + "-"*60 + "\n")
    print(agente.handle_interaction("Muestra los pubs disponibles"))

if __name__ == "__main__":
    main()
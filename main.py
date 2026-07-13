# main.py
from skills import DataLoaderSkill, SearchNightlifeSkill
from agent import NightlifeGuideAgent

import os # Asegúrate de tener este import al inicio del archivo

def main():
    # Obtiene la ruta absoluta de la carpeta donde está este archivo main.py
    ruta_base = os.path.dirname(os.path.abspath(__file__))
    ruta_json = os.path.join(ruta_base, "zonas_mvp.json")

    # Ingesta controlada del archivo de entrada usando la ruta dinámica
    io_skill = DataLoaderSkill(file_path=ruta_json)
    raw_data = io_skill.execute()
    
    # Configuración de comportamiento y personalización del Agente de IA
    custom_behavior = {
        "tone": "Seguro y Sofisticado",
        "restrictions": ["filtrar_seguridad"]
    }

    # Inicialización e inyección de dependencias en caliente
    agente = NightlifeGuideAgent(name="NightGuide-VIP", behavior_config=custom_behavior)
    agente.register_skill("venue_search", SearchNightlifeSkill(raw_data))

    # Suite de validación de flujos desacoplados
    print(agente.handle_interaction("Quiero buscar un bar elegante"))
    print("\n" + "-"*60 + "\n")
    print(agente.handle_interaction("Muestra discotecas disponibles"))

if __name__ == "__main__":
    main()
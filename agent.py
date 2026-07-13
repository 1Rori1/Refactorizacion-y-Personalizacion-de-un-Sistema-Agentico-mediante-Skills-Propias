# agent.py
from abc import ABC, abstractmethod
from typing import Dict, Any

class BaseAgentTemplate(ABC):
    def __init__(self, name: str, behavior_config: Dict[str, Any]):
        self.name = name
        # Parámetros para la personalización y restricciones del comportamiento de la IA
        self.tone = behavior_config.get("tone", "neutral")
        self.restrictions = behavior_config.get("restrictions", [])
        self._skills: Dict[str, Any] = {}

    def register_skill(self, skill_name: str, skill_instance: Any) -> None:
        # Validación de interfaz para asegurar el cumplimiento del contrato operacional
        if not hasattr(skill_instance, "execute"):
            raise TypeError(f"La herramienta '{skill_name}' carece del método mandatorio 'execute'.")
        self._skills[skill_name] = skill_instance

    @abstractmethod
    def handle_interaction(self, user_prompt: str) -> str:
        pass

class NightlifeGuideAgent(BaseAgentTemplate):
    def handle_interaction(self, user_prompt: str) -> str:
        cleaned_prompt = user_prompt.lower()
        category_target = None
        
        if "bar" in cleaned_prompt: category_target = "bar"
        elif "disco" in cleaned_prompt: category_target = "discoteca"
        elif "pub" in cleaned_prompt: category_target = "pub"

        if not category_target:
            return f"[{self.name} - {self.tone.upper()}]: No detecté categorías válidas en su solicitud."

        search_skill = self._skills.get("venue_search")
        if not search_skill:
            return f"[{self.name}]: Error de infraestructura: Skill 'venue_search' no registrada."

        matches = search_skill.execute(category_target)
        if not matches:
            return f"[{self.name}]: No hay resultados disponibles para '{category_target}'."

        output = [f"[{self.name} - Modo {self.tone.upper()}]: Opciones recomendadas:"]
        for v in matches:
            # Control de guardrail personalizado inyectado dinámicamente
            if "filtrar_seguridad" in self.restrictions and v.get("safety_level") != "Alto":
                continue
            output.append(f" * {v['name']} ({v['zone']}) - {v['description']}")
            
        return "\n".join(output)
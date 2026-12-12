"""Sistema de Análise de País — motor de cálculo."""
from .config import carregar_config
from .motor import analisar

__all__ = ["carregar_config", "analisar"]

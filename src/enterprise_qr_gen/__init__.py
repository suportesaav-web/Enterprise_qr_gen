"""Enterprise QR Gen - Suíte Corporativa de Geração de QR Codes.

Versão: 4.0
Autoria: Jonatan Severo (Saavedra Suporte Web)
"""

from .validators import normalizar_e_validar_url
from .engine import QRGeneratorEngine
from .ui import QRCodeGeneratorApp

__version__ = "4.0.0"
__all__ = ["normalizar_e_validar_url", "QRGeneratorEngine", "QRCodeGeneratorApp"]

#!/usr/bin/env python3
"""Enterprise QR Gen - Ponto de Entrada Principal da Aplicação."""

import sys
import os

# Adiciona o diretório src ao path do Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from enterprise_qr_gen.ui import QRCodeGeneratorApp


def main():
    app = QRCodeGeneratorApp()
    app.mainloop()


if __name__ == "__main__":
    main()

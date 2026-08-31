#!/usr/bin/env python3
"""Enterprise QR Gen - Ponto de Entrada Principal da Aplicação."""

import os
import sys

# Quando rodando a partir do código fonte (não compilado), adiciona src/ ao sys.path
if not getattr(sys, "frozen", False):
    src_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "src")
    if src_path not in sys.path:
        sys.path.insert(0, src_path)

from enterprise_qr_gen.ui import QRCodeGeneratorApp


def main():
    app = QRCodeGeneratorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
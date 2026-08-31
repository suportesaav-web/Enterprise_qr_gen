import csv
import io
import os
import re
import sys
from typing import Optional, Dict, List, Tuple
import qrcode
import qrcode.image.svg
from PIL import Image, ImageDraw


class QRGeneratorEngine:
    """Motor desacoplado de geração e processamento de QR Codes."""

    COLOR_PRESETS: Dict[str, Dict[str, str]] = {
        "Saavedra Oficial": {"fill": "#1a365d", "back": "#ffffff"},
        "Dark Neon": {"fill": "#00d2ff", "back": "#111827"},
        "Verde Saúde": {"fill": "#047857", "back": "#ffffff"},
        "Clássico P&B": {"fill": "#000000", "back": "#ffffff"},
        "Personalizado": {"fill": "#1a365d", "back": "#ffffff"},
    }

    RESOLUTION_MAP: Dict[str, int] = {
        "Normal (~450px)": 10,
        "Alta Resolução (~1200px)": 25,
        "Ultra HD (~2400px)": 50,
    }

    @staticmethod
    def gerar_qr_code(
        data: str,
        logo_path: Optional[str] = None,
        fill_color: str = "#1a365d",
        back_color: str = "#ffffff",
        logo_bg_padding: int = 6,
        box_size: int = 10,
    ) -> Image.Image:
        """Gera imagem PIL do QR Code com logotipo central e alta resiliência (ERROR_CORRECT_H)."""
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img_qr = qr.make_image(
            fill_color=fill_color, back_color=back_color
        ).convert("RGB")

        if logo_path and os.path.exists(logo_path):
            try:
                logo = Image.open(logo_path)
            except Exception as e:
                raise ValueError(f"Não foi possível abrir a imagem do logo:\n{e}")

            largura_qr, altura_qr = img_qr.size
            tamanho_max_logo = int(largura_qr * 0.22)

            logo.thumbnail(
                (tamanho_max_logo, tamanho_max_logo),
                Image.Resampling.LANCZOS,
            )
            largura_logo, altura_logo = logo.size

            # Cálculo de posição centralizada
            pos_x = (largura_qr - largura_logo) // 2
            pos_y = (altura_qr - altura_logo) // 2

            # Máscara/caixa de fundo
            draw = ImageDraw.Draw(img_qr)
            box_coords = [
                pos_x - logo_bg_padding,
                pos_y - logo_bg_padding,
                pos_x + largura_logo + logo_bg_padding,
                pos_y + altura_logo + logo_bg_padding,
            ]
            draw.rectangle(box_coords, fill=back_color)

            if logo.mode in ("RGBA", "LA"):
                img_qr.paste(logo, (pos_x, pos_y), logo)
            else:
                img_qr.paste(logo, (pos_x, pos_y))

        return img_qr

    @staticmethod
    def gerar_svg(
        data: str,
        fill_color: str = "#1a365d",
        back_color: str = "#ffffff",
    ) -> str:
        """Gera o código XML/SVG do QR Code vetorial."""
        factory = qrcode.image.svg.SvgPathImage
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
            image_factory=factory,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img_svg = qr.make_image(fill_color=fill_color, back_color=back_color)
        stream = io.BytesIO()
        img_svg.save(stream)
        return stream.getvalue().decode("utf-8")

    @staticmethod
    def salvar_arquivo(
        caminho_destino: str,
        imagem_pil: Image.Image,
        data: str,
        fill_color: str = "#1a365d",
        back_color: str = "#ffffff",
    ) -> None:
        """Salva o QR code no caminho especificado, inferindo o formato pela extensão."""
        ext = os.path.splitext(caminho_destino)[1].lower()

        if ext == ".svg":
            svg_content = QRGeneratorEngine.gerar_svg(data, fill_color, back_color)
            with open(caminho_destino, "w", encoding="utf-8") as f:
                f.write(svg_content)
        elif ext == ".pdf":
            imagem_rgb = imagem_pil.convert("RGB")
            imagem_rgb.save(caminho_destino, "PDF", resolution=300.0)
        elif ext in (".jpg", ".jpeg"):
            imagem_rgb = imagem_pil.convert("RGB")
            imagem_rgb.save(caminho_destino, "JPEG", quality=95)
        else:  # Padrão PNG
            imagem_pil.save(caminho_destino, "PNG")

    @staticmethod
    def copiar_para_clipboard(image: Image.Image) -> bool:
        """Copia a imagem PIL para a Área de Transferência no Windows (Bitmap DIB 64-bit)."""
        if sys.platform != "win32":
            return False

        try:
            import ctypes
            from ctypes import c_void_p, c_size_t, c_uint

            output = io.BytesIO()
            image.convert("RGB").save(output, "BMP")
            data = output.getvalue()[14:]  # Remove o cabeçalho BMP de 14 bytes para DIB
            output.close()

            user32 = ctypes.windll.user32
            kernel32 = ctypes.windll.kernel32

            kernel32.GlobalAlloc.restype = c_void_p
            kernel32.GlobalAlloc.argtypes = [c_uint, c_size_t]
            kernel32.GlobalLock.restype = c_void_p
            kernel32.GlobalLock.argtypes = [c_void_p]
            kernel32.GlobalUnlock.argtypes = [c_void_p]

            user32.OpenClipboard.restype = ctypes.c_bool
            user32.OpenClipboard.argtypes = [c_void_p]
            user32.EmptyClipboard.restype = ctypes.c_bool
            user32.SetClipboardData.restype = c_void_p
            user32.SetClipboardData.argtypes = [c_uint, c_void_p]
            user32.CloseClipboard.restype = ctypes.c_bool

            GMEM_MOVEABLE = 0x0002
            CF_DIB = 8

            h_global = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(data))
            if not h_global:
                return False

            p_global = kernel32.GlobalLock(h_global)
            if not p_global:
                kernel32.GlobalFree(h_global)
                return False

            ctypes.memmove(p_global, data, len(data))
            kernel32.GlobalUnlock(h_global)

            if not user32.OpenClipboard(None):
                kernel32.GlobalFree(h_global)
                return False

            user32.EmptyClipboard()
            user32.SetClipboardData(CF_DIB, h_global)
            user32.CloseClipboard()
            return True
        except Exception:
            return False

    @staticmethod
    def processar_arquivo_lote(
        caminho_arquivo: str,
    ) -> List[Tuple[str, str]]:
        """Lê um arquivo CSV ou TXT contendo URLs e nomes para os arquivos.

        Retorna lista de tuplas (url, nome_arquivo_sem_extensao).
        """
        itens: List[Tuple[str, str]] = []
        if not os.path.exists(caminho_arquivo):
            raise FileNotFoundError("Arquivo de lote não encontrado.")

        ext = os.path.splitext(caminho_arquivo)[1].lower()

        with open(caminho_arquivo, "r", encoding="utf-8-sig") as f:
            if ext == ".csv":
                reader = csv.reader(f)
                for i, row in enumerate(reader, start=1):
                    if not row:
                        continue
                    url = row[0].strip()
                    if not url or url.lower() in ("url", "link", "endereco"):
                        continue
                    nome = row[1].strip() if len(row) > 1 and row[1].strip() else f"qrcode_{i}"
                    nome_seguro = re.sub(r'[\\/*?:"<>|]', "_", nome)
                    itens.append((url, nome_seguro))
            else:  # TXT linha por linha
                for i, linha in enumerate(f, start=1):
                    linha = linha.strip()
                    if not linha:
                        continue
                    if "," in linha:
                        partes = linha.split(",", 1)
                        url = partes[0].strip()
                        nome = partes[1].strip()
                    elif ";" in linha:
                        partes = linha.split(";", 1)
                        url = partes[0].strip()
                        nome = partes[1].strip()
                    else:
                        url = linha
                        nome = f"qrcode_{i}"
                    nome_seguro = re.sub(r'[\\/*?:"<>|]', "_", nome)
                    itens.append((url, nome_seguro))

        return itens

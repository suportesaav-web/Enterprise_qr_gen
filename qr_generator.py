import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import qrcode
from PIL import Image


def normalizar_e_validar_url(url):
    url = url.strip()
    if not url:
        return None, "O campo de URL não pode estar vazio."

    # Adiciona protocolo https:// se omitido
    if not re.match(r"^(?:http|ftp)s?://", url, re.IGNORECASE):
        url = "https://" + url

    regex = re.compile(
        r"^(?:http|ftp)s?://"  # http:// ou https://
        r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+"
        r"[A-Z0-9-]{2,}\.?|"  # domínio com TLD >= 2
        r"localhost|"  # localhost
        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # IP
        r"(?::\d+)?"  # porta opcional
        r"(?:/?|[/?]\S+)$",
        re.IGNORECASE,
    )

    if not re.match(regex, url):
        msg = (
            "Por favor, insira um endereço web válido "
            "(ex: https://... ou exemplo.com)."
        )
        return None, msg

    return url, None


class QRCodeGeneratorApp:
    def __init__(self, root_window):
        self.root = root_window
        self.root.title("Generator Suite v2.1")
        self.root.geometry("540x320")
        self.root.configure(bg="#f4f7f6")
        self.root.resizable(False, False)
        self.root.eval("tk::PlaceWindow . center")

        # Estilos ttk
        self.style = ttk.Style()
        self.style.configure("TFrame", background="#f4f7f6")
        self.style.configure(
            "TLabel", background="#f4f7f6", foreground="#1a365d"
        )

        self.setup_ui()

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        lbl_titulo = ttk.Label(
            main_frame,
            text="Gerador de QR Code Avançado",
            font=("Segoe UI", 14, "bold"),
        )
        lbl_titulo.pack(anchor=tk.W, pady=(0, 2))

        lbl_sub = ttk.Label(
            main_frame,
            text="Insira o link para geração de imagem de alta resiliência:",
            font=("Segoe UI", 9),
        )
        lbl_sub.pack(anchor=tk.W, pady=(0, 12))

        # Campo de URL
        self.entry_link = ttk.Entry(
            main_frame, font=("Segoe UI", 10), width=50
        )
        self.entry_link.pack(fill=tk.X, pady=(0, 12))
        self.entry_link.focus()

        # Seção de Logotipo Opcional
        lbl_logo = ttk.Label(
            main_frame,
            text="Logotipo / Imagem Central (Opcional):",
            font=("Segoe UI", 9, "bold"),
        )
        lbl_logo.pack(anchor=tk.W, pady=(0, 4))

        frame_logo = ttk.Frame(main_frame)
        frame_logo.pack(fill=tk.X, pady=(0, 18))

        self.entry_logo = ttk.Entry(
            frame_logo, font=("Segoe UI", 9), state="readonly"
        )
        self.entry_logo.pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5)
        )

        btn_buscar_logo = ttk.Button(
            frame_logo, text="Procurar...", command=self.selecionar_logo
        )
        btn_buscar_logo.pack(side=tk.LEFT, padx=(0, 5))

        btn_limpar_logo = ttk.Button(
            frame_logo, text="Limpar", command=self.limpar_logo
        )
        btn_limpar_logo.pack(side=tk.LEFT)

        # Botão Principal de Processamento
        btn_processar = ttk.Button(
            main_frame,
            text="Iniciar Processamento e Salvar",
            command=self.gerar_qr_code_avancado,
        )
        btn_processar.pack(fill=tk.X)

    def selecionar_logo(self):
        caminho = filedialog.askopenfilename(
            title="Selecionar Logotipo / Imagem",
            filetypes=[
                (
                    "Arquivos de Imagem",
                    "*.png *.jpg *.jpeg *.bmp *.webp",
                ),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            self.entry_logo.config(state="normal")
            self.entry_logo.delete(0, tk.END)
            self.entry_logo.insert(0, caminho)
            self.entry_logo.config(state="readonly")

    def limpar_logo(self):
        self.entry_logo.config(state="normal")
        self.entry_logo.delete(0, tk.END)
        self.entry_logo.config(state="readonly")

    def gerar_qr_code_avancado(self):
        raw_url = self.entry_link.get()

        # 1. Validação e Normalização de URL
        link_formulario, erro_url = normalizar_e_validar_url(raw_url)
        if erro_url:
            messagebox.showwarning("Validação", erro_url)
            return

        # 2. Obter Logotipo (se selecionado na UI)
        caminho_logo = self.entry_logo.get().strip()

        # 3. Solicitar local de salvamento do QR Code Final
        caminho_salvar = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("Imagem PNG", "*.png")],
            title="Salvar QR Code Como ...",
            initialfile="qrcode_gerado.png",
        )

        if not caminho_salvar:
            return  # Usuário cancelou o salvamento

        try:
            # Configuração com resiliência H e versão dinâmica (version=None)
            qr = qrcode.QRCode(
                version=None,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            qr.add_data(link_formulario)
            qr.make(fit=True)

            # Gera em RGB para mesclagem de cores do logo
            img_qr = qr.make_image(
                fill_color="#1a365d", back_color="white"
            ).convert("RGB")

            # 4. Injeção e Redimensionamento da Imagem Escolhida
            if caminho_logo and os.path.exists(caminho_logo):
                logo = Image.open(caminho_logo)

                # Redimensiona mantendo proporção até 20% do QR Code
                largura_qr, altura_qr = img_qr.size
                tamanho_max_logo = int(largura_qr * 0.2)

                logo.thumbnail(
                    (tamanho_max_logo, tamanho_max_logo),
                    Image.Resampling.LANCZOS,
                )

                # Posição centralizada
                largura_logo, altura_logo = logo.size
                pos_x = (largura_qr - largura_logo) // 2
                pos_y = (altura_qr - altura_logo) // 2

                if logo.mode in ("RGBA", "LA"):
                    img_qr.paste(logo, (pos_x, pos_y), logo)
                else:
                    img_qr.paste(logo, (pos_x, pos_y))

            # 5. Salva o arquivo final
            img_qr.save(caminho_salvar)
            msg_sucesso = (
                f"QR Code exportado com sucesso!\n\n"
                f"Salvo em:\n{caminho_salvar}"
            )
            messagebox.showinfo("Sucesso", msg_sucesso)
            self.entry_link.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror(
                "Erro Operacional",
                f"Falha ao processar e salvar a imagem:\n{e}",
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeGeneratorApp(root)
    root.mainloop()

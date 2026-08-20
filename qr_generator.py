import os
import re
from typing import Tuple, Optional
from urllib.parse import urlparse
import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser
import qrcode
from PIL import Image, ImageDraw
import customtkinter as ctk

# Configuração Padrão do CustomTkinter
ctk.set_appearance_mode("System")  # Segue o tema do SO
ctk.set_default_color_theme("blue")

def normalizar_e_validar_url(url: str) -> Tuple[Optional[str], Optional[str]]:
    """Normaliza e valida a URL informada pelo usuário.

    Returns:
        Tuple[Optional[str], Optional[str]]: (url_normalizada, mensagem_erro)
    """
    url = url.strip()
    if not url:
        return None, "O campo de URL não pode estar vazio."

    # Adiciona protocolo https:// se omitido
    if not re.match(r"^(?:http|ftp)s?://", url, re.IGNORECASE):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        # Requer netloc válido (ex: exemplo.com, localhost ou IP)
        is_local = parsed.netloc.lower() == "localhost"
        has_dot = "." in parsed.netloc
        if not parsed.netloc or (not has_dot and not is_local):
            msg = (
                "Por favor, insira um endereço web válido "
                "(ex: https://... ou exemplo.com)."
            )
            return None, msg
        return url, None
    except Exception:
        return None, "Ocorreu um erro ao validar a sintaxe da URL."


class QRGeneratorEngine:
    """Motor de geração de QR Code desacoplado da interface gráfica."""

    @staticmethod
    def gerar_qr_code(
        data: str,
        logo_path: Optional[str] = None,
        fill_color: str = "#1a365d",
        back_color: str = "#ffffff",
        logo_bg_padding: int = 4,
    ) -> Image.Image:
        """Gera a imagem PIL do QR Code com logotipo central."""
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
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


class QRCodeGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Enterprise QR Gen v3.0")
        self.geometry("850x550")
        self.resizable(False, False)

        # Estado da aplicação
        self.qr_color = "#1a365d"
        self.bg_color = "#ffffff"
        self.current_qr_image: Optional[Image.Image] = None

        self.setup_ui()
        self.centralizar_janela()

    def centralizar_janela(self):
        """Centraliza a janela principal no monitor."""
        self.update_idletasks()
        largura = 850
        altura = 550
        pos_x = (self.winfo_screenwidth() // 2) - (largura // 2)
        pos_y = (self.winfo_screenheight() // 2) - (altura // 2)
        self.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

    def setup_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ====== PAINEL ESQUERDO (CONTROLES) ======
        self.frame_left = ctk.CTkFrame(self, corner_radius=10)
        self.frame_left.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        lbl_titulo = ctk.CTkLabel(self.frame_left, text="Gerador de QR Code", font=ctk.CTkFont(size=22, weight="bold"))
        lbl_titulo.pack(pady=(20, 5), padx=20, anchor="w")

        lbl_sub = ctk.CTkLabel(self.frame_left, text="Insira o link para gerar a imagem de alta resiliência:", font=ctk.CTkFont(size=12))
        lbl_sub.pack(pady=(0, 20), padx=20, anchor="w")

        # URL Input
        self.entry_link = ctk.CTkEntry(self.frame_left, placeholder_text="https://...", height=35)
        self.entry_link.pack(fill="x", pady=(0, 20), padx=20)
        self.entry_link.bind("<Return>", lambda event: self.gerar_preview())

        # Logo Input
        lbl_logo = ctk.CTkLabel(self.frame_left, text="Logotipo / Imagem Central (Opcional):", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_logo.pack(pady=(0, 5), padx=20, anchor="w")

        frame_logo = ctk.CTkFrame(self.frame_left, fg_color="transparent")
        frame_logo.pack(fill="x", padx=20, pady=(0, 20))

        self.entry_logo = ctk.CTkEntry(frame_logo, placeholder_text="Nenhum selecionado", height=35)
        self.entry_logo.configure(state="readonly")
        self.entry_logo.pack(side="left", fill="x", expand=True, padx=(0, 10))

        btn_buscar_logo = ctk.CTkButton(frame_logo, text="Procurar...", width=80, height=35, command=self.selecionar_logo)
        btn_buscar_logo.pack(side="left", padx=(0, 5))

        btn_limpar_logo = ctk.CTkButton(frame_logo, text="X", width=35, height=35, fg_color="transparent", border_width=1, text_color=("black", "white"), command=self.limpar_logo)
        btn_limpar_logo.pack(side="left")

        # Seleção de Cores
        lbl_cores = ctk.CTkLabel(self.frame_left, text="Cores Personalizadas:", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_cores.pack(pady=(0, 5), padx=20, anchor="w")

        frame_cores = ctk.CTkFrame(self.frame_left, fg_color="transparent")
        frame_cores.pack(fill="x", padx=20, pady=(0, 30))

        self.btn_cor_qr = ctk.CTkButton(frame_cores, text="Cor do QR", command=self.escolher_cor_qr, fg_color=self.qr_color, text_color="white", height=35)
        self.btn_cor_qr.pack(side="left", expand=True, padx=(0, 5))

        self.btn_cor_bg = ctk.CTkButton(frame_cores, text="Cor de Fundo", command=self.escolher_cor_bg, fg_color=self.bg_color, text_color="black", height=35)
        self.btn_cor_bg.pack(side="left", expand=True, padx=(5, 0))

        # Espaçador Flexível
        ctk.CTkLabel(self.frame_left, text="").pack(expand=True)

        # Botão Gerar Preview
        btn_gerar = ctk.CTkButton(self.frame_left, text="Gerar Preview", height=45, font=ctk.CTkFont(size=15, weight="bold"), command=self.gerar_preview)
        btn_gerar.pack(pady=20, padx=20, fill="x", side="bottom")

        # ====== PAINEL DIREITO (PREVIEW) ======
        self.frame_right = ctk.CTkFrame(self, corner_radius=10)
        self.frame_right.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")
        self.frame_right.grid_rowconfigure(0, weight=1)
        self.frame_right.grid_columnconfigure(0, weight=1)

        self.lbl_preview = ctk.CTkLabel(self.frame_right, text="O Preview do QR Code aparecerá aqui.", text_color="gray")
        self.lbl_preview.grid(row=0, column=0, pady=20, padx=20, sticky="nsew")

        self.btn_salvar = ctk.CTkButton(self.frame_right, text="Salvar Imagem", height=45, font=ctk.CTkFont(size=15, weight="bold"), state="disabled", command=self.salvar_imagem, fg_color="green", hover_color="darkgreen")
        self.btn_salvar.grid(row=1, column=0, pady=20, padx=20, sticky="ew")

    def escolher_cor_qr(self):
        cor = colorchooser.askcolor(title="Escolher Cor do QR Code", initialcolor=self.qr_color)[1]
        if cor:
            self.qr_color = cor
            self.btn_cor_qr.configure(fg_color=cor)

    def escolher_cor_bg(self):
        cor = colorchooser.askcolor(title="Escolher Cor de Fundo", initialcolor=self.bg_color)[1]
        if cor:
            self.bg_color = cor
            self.btn_cor_bg.configure(fg_color=cor)
            
            # Ajustar cor do texto para contraste (simplificado)
            self.btn_cor_bg.configure(text_color="black" if int(cor[1:3], 16) > 128 else "white")

    def selecionar_logo(self):
        caminho = filedialog.askopenfilename(
            title="Selecionar Logotipo / Imagem",
            filetypes=[
                ("Arquivos de Imagem", "*.png *.jpg *.jpeg *.bmp *.webp"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            self.entry_logo.configure(state="normal")
            self.entry_logo.delete(0, tk.END)
            self.entry_logo.insert(0, caminho)
            self.entry_logo.configure(state="readonly")

    def limpar_logo(self):
        self.entry_logo.configure(state="normal")
        self.entry_logo.delete(0, tk.END)
        self.entry_logo.configure(state="readonly")

    def gerar_preview(self):
        raw_url = self.entry_link.get()

        link_formulario, erro_url = normalizar_e_validar_url(raw_url)
        if erro_url:
            messagebox.showwarning("Validação", erro_url)
            return

        caminho_logo = self.entry_logo.get().strip()
        if caminho_logo and not os.path.exists(caminho_logo):
            messagebox.showwarning("Aviso de Logotipo", "Arquivo de logotipo não encontrado.\nGerando sem logotipo.")
            caminho_logo = None

        try:
            # Geração da Imagem
            self.current_qr_image = QRGeneratorEngine.gerar_qr_code(
                data=link_formulario,
                logo_path=caminho_logo,
                fill_color=self.qr_color,
                back_color=self.bg_color,
            )

            # Redimensionar para o preview no CTk (Aprox. 300x300 pixels)
            ctk_img = ctk.CTkImage(light_image=self.current_qr_image, dark_image=self.current_qr_image, size=(300, 300))
            self.lbl_preview.configure(image=ctk_img, text="")
            
            # Habilitar botão de salvar
            self.btn_salvar.configure(state="normal")

        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao processar a imagem:\n{e}")

    def salvar_imagem(self):
        if not self.current_qr_image:
            return

        caminho_salvar = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("Imagem PNG", "*.png")],
            title="Salvar QR Code Como ...",
            initialfile="qrcode_gerado.png",
        )

        if caminho_salvar:
            try:
                self.current_qr_image.save(caminho_salvar)
                messagebox.showinfo("Sucesso", f"QR Code exportado com sucesso!\n\n{caminho_salvar}")
            except Exception as e:
                messagebox.showerror("Erro Operacional", f"Falha ao salvar a imagem:\n{e}")

if __name__ == "__main__":
    app = QRCodeGeneratorApp()
    app.mainloop()

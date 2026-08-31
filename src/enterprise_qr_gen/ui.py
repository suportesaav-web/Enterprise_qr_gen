import os
import threading
from typing import Optional
import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser
from PIL import Image
import customtkinter as ctk

from .validators import normalizar_e_validar_url
from .engine import QRGeneratorEngine

# Configuração Padrão do CustomTkinter
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class QRCodeGeneratorApp(ctk.CTk):
    """Interface Gráfica Desktop do Enterprise QR Gen desenvolvida em CustomTkinter."""

    def __init__(self):
        super().__init__()
        self.title("Enterprise QR Gen v4.0")
        self.geometry("950x650")
        self.minsize(880, 600)

        # Estado da aplicação
        self.qr_color = "#1a365d"
        self.bg_color = "#ffffff"
        self.current_qr_image: Optional[Image.Image] = None
        self.current_url: str = ""
        self.is_processing_batch = False

        self.setup_ui()
        self.centralizar_janela()

    def centralizar_janela(self):
        """Centraliza a janela principal no monitor."""
        self.update_idletasks()
        largura = 950
        altura = 650
        pos_x = max(0, (self.winfo_screenwidth() // 2) - (largura // 2))
        pos_y = max(0, (self.winfo_screenheight() // 2) - (altura // 2))
        self.geometry(f"{largura}x{altura}+{pos_x}+{pos_y}")

    def setup_ui(self):
        # Abas principais
        self.tabview = ctk.CTkTabview(self, corner_radius=12)
        self.tabview.pack(fill="both", expand=True, padx=15, pady=15)

        self.tab_single = self.tabview.add("  Gerador Individual  ")
        self.tab_batch = self.tabview.add("  Geração em Lote  ")

        self.setup_single_ui()
        self.setup_batch_ui()

    def setup_single_ui(self):
        self.tab_single.grid_columnconfigure(0, weight=1)
        self.tab_single.grid_columnconfigure(1, weight=1)
        self.tab_single.grid_rowconfigure(0, weight=1)

        # ====== PAINEL ESQUERDO (CONTROLES INDIVIDUAIS) ======
        self.frame_left = ctk.CTkFrame(self.tab_single, corner_radius=10)
        self.frame_left.grid(row=0, column=0, padx=(10, 10), pady=10, sticky="nsew")

        lbl_titulo = ctk.CTkLabel(
            self.frame_left, text="Criar QR Code Individual", font=ctk.CTkFont(size=20, weight="bold")
        )
        lbl_titulo.pack(pady=(15, 2), padx=20, anchor="w")

        lbl_sub = ctk.CTkLabel(
            self.frame_left,
            text="Insira o link e personalize o estilo visual institucional:",
            font=ctk.CTkFont(size=12),
        )
        lbl_sub.pack(pady=(0, 15), padx=20, anchor="w")

        # URL Input
        lbl_url = ctk.CTkLabel(self.frame_left, text="URL / Link de Destino:", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_url.pack(pady=(0, 3), padx=20, anchor="w")
        self.entry_link = ctk.CTkEntry(self.frame_left, placeholder_text="https://seusite.com.br", height=35)
        self.entry_link.pack(fill="x", pady=(0, 15), padx=20)
        self.entry_link.bind("<Return>", lambda event: self.gerar_preview())

        # Logo Input
        lbl_logo = ctk.CTkLabel(
            self.frame_left, text="Logotipo Central (Opcional):", font=ctk.CTkFont(size=13, weight="bold")
        )
        lbl_logo.pack(pady=(0, 3), padx=20, anchor="w")

        frame_logo = ctk.CTkFrame(self.frame_left, fg_color="transparent")
        frame_logo.pack(fill="x", padx=20, pady=(0, 15))

        self.entry_logo = ctk.CTkEntry(frame_logo, placeholder_text="Nenhum arquivo selecionado", height=35)
        self.entry_logo.configure(state="readonly")
        self.entry_logo.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn_buscar_logo = ctk.CTkButton(frame_logo, text="Procurar...", width=80, height=35, command=self.selecionar_logo)
        btn_buscar_logo.pack(side="left", padx=(0, 5))

        btn_limpar_logo = ctk.CTkButton(
            frame_logo,
            text="X",
            width=35,
            height=35,
            fg_color="transparent",
            border_width=1,
            text_color=("black", "white"),
            command=self.limpar_logo,
        )
        btn_limpar_logo.pack(side="left")

        # Seletor de Presets e Cores
        lbl_paleta = ctk.CTkLabel(self.frame_left, text="Paleta e Cores:", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_paleta.pack(pady=(0, 3), padx=20, anchor="w")

        frame_presets = ctk.CTkFrame(self.frame_left, fg_color="transparent")
        frame_presets.pack(fill="x", padx=20, pady=(0, 10))

        self.combo_presets = ctk.CTkComboBox(
            frame_presets,
            values=list(QRGeneratorEngine.COLOR_PRESETS.keys()),
            command=self.aplicar_preset,
            height=35,
        )
        self.combo_presets.set("Saavedra Oficial")
        self.combo_presets.pack(fill="x")

        frame_cores = ctk.CTkFrame(self.frame_left, fg_color="transparent")
        frame_cores.pack(fill="x", padx=20, pady=(0, 15))

        self.btn_cor_qr = ctk.CTkButton(
            frame_cores,
            text="Cor QR Code",
            command=self.escolher_cor_qr,
            fg_color=self.qr_color,
            text_color="white",
            height=35,
        )
        self.btn_cor_qr.pack(side="left", expand=True, padx=(0, 5))

        self.btn_cor_bg = ctk.CTkButton(
            frame_cores,
            text="Cor Fundo",
            command=self.escolher_cor_bg,
            fg_color=self.bg_color,
            text_color="black",
            height=35,
        )
        self.btn_cor_bg.pack(side="left", expand=True, padx=(5, 0))

        # Seletor de Resolução
        lbl_res = ctk.CTkLabel(self.frame_left, text="Resolução de Saída:", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_res.pack(pady=(0, 3), padx=20, anchor="w")

        self.combo_resolucao = ctk.CTkComboBox(
            self.frame_left,
            values=list(QRGeneratorEngine.RESOLUTION_MAP.keys()),
            height=35,
        )
        self.combo_resolucao.set("Normal (~450px)")
        self.combo_resolucao.pack(fill="x", padx=20, pady=(0, 15))

        # Espaçador Flexível
        ctk.CTkLabel(self.frame_left, text="").pack(expand=True)

        # Botão Gerar Preview
        btn_gerar = ctk.CTkButton(
            self.frame_left,
            text="Gerar Preview",
            height=45,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.gerar_preview,
        )
        btn_gerar.pack(pady=15, padx=20, fill="x", side="bottom")

        # ====== PAINEL DIREITO (PREVIEW E EXPORTAÇÃO) ======
        self.frame_right = ctk.CTkFrame(self.tab_single, corner_radius=10)
        self.frame_right.grid(row=0, column=1, padx=(10, 10), pady=10, sticky="nsew")
        self.frame_right.grid_rowconfigure(0, weight=1)
        self.frame_right.grid_columnconfigure(0, weight=1)

        self.lbl_preview = ctk.CTkLabel(
            self.frame_right,
            text="O Preview do QR Code aparecerá aqui após clicar em 'Gerar Preview'.",
            text_color="gray",
        )
        self.lbl_preview.grid(row=0, column=0, pady=20, padx=20, sticky="nsew")

        # Ações de Exportação
        frame_acoes = ctk.CTkFrame(self.frame_right, fg_color="transparent")
        frame_acoes.grid(row=1, column=0, pady=15, padx=20, sticky="ew")
        frame_acoes.grid_columnconfigure(0, weight=1)
        frame_acoes.grid_columnconfigure(1, weight=1)

        self.btn_copiar = ctk.CTkButton(
            frame_acoes,
            text="Copiar Imagem",
            height=42,
            font=ctk.CTkFont(size=14, weight="bold"),
            state="disabled",
            command=self.copiar_imagem_clipboard,
            fg_color="#3b82f6",
            hover_color="#2563eb",
        )
        self.btn_copiar.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        self.btn_salvar = ctk.CTkButton(
            frame_acoes,
            text="Salvar Arquivo",
            height=42,
            font=ctk.CTkFont(size=14, weight="bold"),
            state="disabled",
            command=self.salvar_imagem,
            fg_color="#10b981",
            hover_color="#059669",
        )
        self.btn_salvar.grid(row=0, column=1, padx=(5, 0), sticky="ew")

    def setup_batch_ui(self):
        self.tab_batch.grid_columnconfigure(0, weight=1)
        self.tab_batch.grid_rowconfigure(0, weight=1)

        frame_batch_container = ctk.CTkFrame(self.tab_batch, corner_radius=10)
        frame_batch_container.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        lbl_batch_titulo = ctk.CTkLabel(
            frame_batch_container, text="Geração de QR Codes em Lote", font=ctk.CTkFont(size=20, weight="bold")
        )
        lbl_batch_titulo.pack(pady=(20, 5), padx=25, anchor="w")

        lbl_batch_sub = ctk.CTkLabel(
            frame_batch_container,
            text="Importe uma planilha (.csv) ou lista (.txt) contendo múltiplos links para gerar todos os arquivos de uma só vez.",
            font=ctk.CTkFont(size=12),
        )
        lbl_batch_sub.pack(pady=(0, 20), padx=25, anchor="w")

        # Seleção de Arquivo CSV/TXT
        lbl_csv = ctk.CTkLabel(frame_batch_container, text="Arquivo de Origem (.CSV ou .TXT):", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_csv.pack(pady=(0, 3), padx=25, anchor="w")

        frame_csv_picker = ctk.CTkFrame(frame_batch_container, fg_color="transparent")
        frame_csv_picker.pack(fill="x", padx=25, pady=(0, 15))

        self.entry_batch_file = ctk.CTkEntry(frame_csv_picker, placeholder_text="Selecione o arquivo com os links", height=35)
        self.entry_batch_file.configure(state="readonly")
        self.entry_batch_file.pack(side="left", fill="x", expand=True, padx=(0, 10))

        btn_browse_csv = ctk.CTkButton(frame_csv_picker, text="Selecionar Arquivo...", width=160, height=35, command=self.selecionar_arquivo_lote)
        btn_browse_csv.pack(side="left")

        # Seleção de Pasta de Destino
        lbl_out = ctk.CTkLabel(frame_batch_container, text="Pasta de Destino para os QR Codes:", font=ctk.CTkFont(size=13, weight="bold"))
        lbl_out.pack(pady=(0, 3), padx=25, anchor="w")

        frame_out_picker = ctk.CTkFrame(frame_batch_container, fg_color="transparent")
        frame_out_picker.pack(fill="x", padx=25, pady=(0, 15))

        self.entry_batch_out = ctk.CTkEntry(frame_out_picker, placeholder_text="Selecione a pasta onde os arquivos serão salvos", height=35)
        self.entry_batch_out.configure(state="readonly")
        self.entry_batch_out.pack(side="left", fill="x", expand=True, padx=(0, 10))

        btn_browse_out = ctk.CTkButton(frame_out_picker, text="Selecionar Pasta...", width=160, height=35, command=self.selecionar_pasta_lote)
        btn_browse_out.pack(side="left")

        # Barra de Progresso e Status
        self.lbl_batch_status = ctk.CTkLabel(frame_batch_container, text="Aguardando início...", font=ctk.CTkFont(size=13))
        self.lbl_batch_status.pack(pady=(10, 5), padx=25, anchor="w")

        self.progress_batch = ctk.CTkProgressBar(frame_batch_container, height=15)
        self.progress_batch.set(0)
        self.progress_batch.pack(fill="x", padx=25, pady=(0, 15))

        # Log/Console de Processamento
        self.textbox_batch_log = ctk.CTkTextbox(frame_batch_container, height=140, corner_radius=8)
        self.textbox_batch_log.pack(fill="both", expand=True, padx=25, pady=(0, 15))
        self.textbox_batch_log.insert("end", "Dica de formato CSV: coluna 1 = URL, coluna 2 (opcional) = Nome do arquivo.\nExemplo:\nhttps://saavedra.com.br/formulario,qr_formulario_atendimento\n\n")

        # Botão Iniciar Lote
        self.btn_iniciar_lote = ctk.CTkButton(
            frame_batch_container,
            text="Iniciar Geração em Lote",
            height=45,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.iniciar_processamento_lote,
            fg_color="#10b981",
            hover_color="#059669",
        )
        self.btn_iniciar_lote.pack(fill="x", padx=25, pady=(0, 20))

    # ====== MÉTODOS DE CONTROLE ======

    def aplicar_preset(self, preset_nome: str):
        preset = QRGeneratorEngine.COLOR_PRESETS.get(preset_nome)
        if preset:
            self.qr_color = preset["fill"]
            self.bg_color = preset["back"]
            self.btn_cor_qr.configure(fg_color=self.qr_color)
            self.btn_cor_bg.configure(fg_color=self.bg_color)
            self.atualizar_contraste_botoes()

    def atualizar_contraste_botoes(self):
        try:
            r = int(self.bg_color[1:3], 16)
            g = int(self.bg_color[3:5], 16)
            b = int(self.bg_color[5:7], 16)
            luminancia = (0.299 * r + 0.587 * g + 0.114 * b)
            self.btn_cor_bg.configure(text_color="black" if luminancia > 128 else "white")
        except Exception:
            pass

    def escolher_cor_qr(self):
        cor = colorchooser.askcolor(title="Escolher Cor do QR Code", initialcolor=self.qr_color)[1]
        if cor:
            self.qr_color = cor
            self.btn_cor_qr.configure(fg_color=cor)
            self.combo_presets.set("Personalizado")

    def escolher_cor_bg(self):
        cor = colorchooser.askcolor(title="Escolher Cor de Fundo", initialcolor=self.bg_color)[1]
        if cor:
            self.bg_color = cor
            self.btn_cor_bg.configure(fg_color=cor)
            self.atualizar_contraste_botoes()
            self.combo_presets.set("Personalizado")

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
        link_normalizado, erro_url = normalizar_e_validar_url(raw_url)
        if erro_url:
            messagebox.showwarning("Validação", erro_url)
            return

        caminho_logo = self.entry_logo.get().strip()
        if caminho_logo and not os.path.exists(caminho_logo):
            messagebox.showwarning("Aviso de Logotipo", "Arquivo de logotipo não encontrado.\nGerando sem logotipo.")
            caminho_logo = None

        res_selecionada = self.combo_resolucao.get()
        box_size = QRGeneratorEngine.RESOLUTION_MAP.get(res_selecionada, 10)

        try:
            self.current_url = link_normalizado
            self.current_qr_image = QRGeneratorEngine.gerar_qr_code(
                data=link_normalizado,
                logo_path=caminho_logo,
                fill_color=self.qr_color,
                back_color=self.bg_color,
                box_size=box_size,
            )

            # Redimensionar para o preview no CTk (Aprox. 280x280 pixels)
            ctk_img = ctk.CTkImage(light_image=self.current_qr_image, dark_image=self.current_qr_image, size=(280, 280))
            self.lbl_preview.configure(image=ctk_img, text="")

            # Habilitar botões de ação
            self.btn_salvar.configure(state="normal")
            self.btn_copiar.configure(state="normal")

        except Exception as e:
            messagebox.showerror("Erro", f"Falha ao processar a imagem:\n{e}")

    def copiar_imagem_clipboard(self):
        if not self.current_qr_image:
            return

        sucesso = QRGeneratorEngine.copiar_para_clipboard(self.current_qr_image)
        if sucesso:
            messagebox.showinfo("Sucesso", "Imagem copiada para a Área de Transferência com sucesso!\nVocê pode colá-la (Ctrl+V) em outros programas.")
        else:
            messagebox.showwarning("Aviso", "Não foi possível copiar para a área de transferência neste sistema operacional.")

    def salvar_imagem(self):
        if not self.current_qr_image or not self.current_url:
            return

        caminho_salvar = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("Imagem PNG (*.png)", "*.png"),
                ("Imagem JPEG (*.jpg)", "*.jpg"),
                ("Documento PDF (*.pdf)", "*.pdf"),
                ("Vetor SVG (*.svg)", "*.svg"),
            ],
            title="Salvar QR Code Como ...",
            initialfile="qrcode_gerado.png",
        )

        if caminho_salvar:
            try:
                QRGeneratorEngine.salvar_arquivo(
                    caminho_destino=caminho_salvar,
                    imagem_pil=self.current_qr_image,
                    data=self.current_url,
                    fill_color=self.qr_color,
                    back_color=self.bg_color,
                )
                messagebox.showinfo("Sucesso", f"QR Code exportado com sucesso!\n\n{caminho_salvar}")
            except Exception as e:
                messagebox.showerror("Erro Operacional", f"Falha ao salvar a imagem:\n{e}")

    # ====== GERAÇÃO EM LOTE ======

    def selecionar_arquivo_lote(self):
        caminho = filedialog.askopenfilename(
            title="Selecionar Arquivo de Lote",
            filetypes=[
                ("Arquivos de Lote (*.csv, *.txt)", "*.csv *.txt"),
                ("Todos os arquivos", "*.*"),
            ],
        )
        if caminho:
            self.entry_batch_file.configure(state="normal")
            self.entry_batch_file.delete(0, tk.END)
            self.entry_batch_file.insert(0, caminho)
            self.entry_batch_file.configure(state="readonly")

    def selecionar_pasta_lote(self):
        pasta = filedialog.askdirectory(title="Selecionar Pasta de Destino")
        if pasta:
            self.entry_batch_out.configure(state="normal")
            self.entry_batch_out.delete(0, tk.END)
            self.entry_batch_out.insert(0, pasta)
            self.entry_batch_out.configure(state="readonly")

    def iniciar_processamento_lote(self):
        if self.is_processing_batch:
            return

        caminho_arquivo = self.entry_batch_file.get().strip()
        pasta_destino = self.entry_batch_out.get().strip()

        if not caminho_arquivo or not os.path.exists(caminho_arquivo):
            messagebox.showwarning("Aviso", "Por favor, selecione um arquivo válido (.csv ou .txt).")
            return

        if not pasta_destino or not os.path.isdir(pasta_destino):
            messagebox.showwarning("Aviso", "Por favor, selecione uma pasta de destino válida.")
            return

        caminho_logo = self.entry_logo.get().strip()
        if caminho_logo and not os.path.exists(caminho_logo):
            caminho_logo = None

        res_selecionada = self.combo_resolucao.get()
        box_size = QRGeneratorEngine.RESOLUTION_MAP.get(res_selecionada, 10)

        self.is_processing_batch = True
        self.btn_iniciar_lote.configure(state="disabled", text="Processando...")
        self.textbox_batch_log.delete("1.0", "end")
        self.progress_batch.set(0)

        threading.Thread(
            target=self._executar_batch_worker,
            args=(caminho_arquivo, pasta_destino, caminho_logo, box_size),
            daemon=True,
        ).start()

    def _executar_batch_worker(self, caminho_arquivo: str, pasta_destino: str, caminho_logo: Optional[str], box_size: int):
        try:
            itens = QRGeneratorEngine.processar_arquivo_lote(caminho_arquivo)
            total = len(itens)
            if total == 0:
                self.after(0, lambda: self._finalizar_batch(0, 0, "Nenhum link encontrado no arquivo."))
                return

            sucesso_count = 0
            erro_count = 0

            for i, (raw_url, nome_arquivo) in enumerate(itens, start=1):
                url_norm, err = normalizar_e_validar_url(raw_url)
                if err:
                    erro_count += 1
                    msg_log = f"[{i}/{total}] FALHA: '{raw_url}' -> {err}\n"
                else:
                    try:
                        img = QRGeneratorEngine.gerar_qr_code(
                            data=url_norm,
                            logo_path=caminho_logo,
                            fill_color=self.qr_color,
                            back_color=self.bg_color,
                            box_size=box_size,
                        )
                        caminho_saida = os.path.join(pasta_destino, f"{nome_arquivo}.png")
                        img.save(caminho_saida, "PNG")
                        sucesso_count += 1
                        msg_log = f"[{i}/{total}] SUCESSO: '{nome_arquivo}.png' gerado.\n"
                    except Exception as ex:
                        erro_count += 1
                        msg_log = f"[{i}/{total}] ERRO ao gerar '{nome_arquivo}': {ex}\n"

                progresso = i / total
                self.after(0, lambda m=msg_log, p=progresso, cur=i, tot=total: self._atualizar_progresso_batch(m, p, cur, tot))

            self.after(0, lambda: self._finalizar_batch(sucesso_count, erro_count))

        except Exception as e:
            self.after(0, lambda: self._finalizar_batch(0, 0, f"Erro geral: {e}"))

    def _atualizar_progresso_batch(self, msg: str, progresso: float, atual: int, total: int):
        self.textbox_batch_log.insert("end", msg)
        self.textbox_batch_log.see("end")
        self.progress_batch.set(progresso)
        self.lbl_batch_status.configure(text=f"Processando: {atual} de {total} ({int(progresso * 100)}%)")

    def _finalizar_batch(self, sucessos: int, erros: int, erro_geral: Optional[str] = None):
        self.is_processing_batch = False
        self.btn_iniciar_lote.configure(state="normal", text="Iniciar Geração em Lote")
        if erro_geral:
            self.lbl_batch_status.configure(text=f"Falha: {erro_geral}")
            messagebox.showerror("Erro em Lote", erro_geral)
        else:
            self.lbl_batch_status.configure(text=f"Concluído! {sucessos} gerados com sucesso, {erros} erros.")
            messagebox.showinfo("Lote Concluído", f"Processamento finalizado!\n\nSucesso: {sucessos}\nErros: {erros}")

import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import qrcode
from PIL import Image, ImageTk


def validar_url(url):
    regex = re.compile(
        r"^(?:http|ftp)s?://"  # http:// ou https://
        r"(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|"  # domínio
        r"localhost|"  # localhost
        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})"  # IP
        r"(?::\d+)?"  # porta opcional
        r"(?:/?|[/?]\S+)$",
        re.IGNORECASE,
    )
    return re.match(regex, url) is not None


def gerar_qr_code_avancado():
    link_formulario = entry_link.get().strip()

    # 1. Validações Iniciais
    if not link_formulario:
        messagebox.showwarning("Validação", "O campo de URL não pode estar vazio.")
        return

    if not validar_url(link_formulario):
        messagebox.showwarning(
            "URL Inválida",
            "Por favor, insira um endereço web válido (ex: https://...).",
        )
        return

    # 2. Seleção opcional do Logotipo/Imagem Central
    resposta_logo = messagebox.askyesno(
        "Logotipo", "Deseja inserir uma imagem ou logotipo no centro do QR Code?"
    )
    caminho_logo = None

    if resposta_logo:
        caminho_logo = filedialog.askopenfilename(
            title="Selecionar Logotipo / Imagem",
            filetypes=[
                (
                    "Arquivos de Imagem",
                    "*.png *.jpg *.jpeg *.bmp *.webp",
                ),
                ("Todos os arquivos", "*.*"),
            ],
        )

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
        # Configuração com alta resiliência (Nível H) para suportar a sobreposição da logo
        qr = qrcode.QRCode(
            version=3,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(link_formulario)
        qr.make(fit=True)

        # Gera em RGB para aceitar a mesclagem de cores do logotipo
        img_qr = qr.make_image(fill_color="#1a365d", back_color="white").convert(
            "RGB"
        )

        # 4. Injeção e Redimensionamento da Imagem Escolhida
        if caminho_logo and os.path.exists(caminho_logo):
            logo = Image.open(caminho_logo)

            # Redimensiona mantendo a proporção para ocupar até 20% do QR Code
            largura_qr, altura_qr = img_qr.size
            tamanho_max_logo = int(largura_qr * 0.2)

            logo.thumbnail((tamanho_max_logo, tamanho_max_logo), Image.Resampling.LANCZOS)

            # Calcula posição centralizada considerando o tamanho real após o thumbnail
            largura_logo, altura_logo = logo.size
            pos_x = (largura_qr - largura_logo) // 2
            pos_y = (altura_qr - altura_logo) // 2

            # Se a imagem for PNG transparente, usa ela mesma como máscara de alpha
            if logo.mode in ("RGBA", "LA"):
                img_qr.paste(logo, (pos_x, pos_y), logo)
            else:
                img_qr.paste(logo, (pos_x, pos_y))

        # 5. Salva o arquivo final
        img_qr.save(caminho_salvar)
        messagebox.showinfo(
            "Sucesso",
            f"QR Code exportado com sucesso!\n\nSalvo em:\n{caminho_salvar}",
        )
        entry_link.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror(
            "Erro Operacional", f"Falha ao processar e salvar a imagem:\n{e}"
        )


# --- Construção da Interface Gráfica Avançada ---
root = tk.Tk()
root.title("Generator Suite v2.1")
root.geometry("520x240")
root.configure(bg="#f4f7f6")
root.resizable(False, False)
root.eval("tk::PlaceWindow . center")

# Estilos ttk
style = ttk.Style()
style.configure("TFrame", background="#f4f7f6")
style.configure("TLabel", background="#f4f7f6", foreground="#1a365d")

main_frame = ttk.Frame(root, padding="25")
main_frame.pack(fill=tk.BOTH, expand=True)

lbl_titulo = ttk.Label(
    main_frame, text="Gerador de QR Code Avançado", font=("Segoe UI", 14, "bold")
)
lbl_titulo.pack(anchor=tk.W, pady=(0, 5))

lbl_sub = ttk.Label(
    main_frame,
    text="Insira o link para geração de imagem de alta resiliência:",
    font=("Segoe UI", 9),
)
lbl_sub.pack(anchor=tk.W, pady=(0, 15))

entry_link = ttk.Entry(main_frame, font=("Segoe UI", 11), width=50)
entry_link.pack(fill=tk.X, pady=(0, 20))
entry_link.focus()

btn_processar = ttk.Button(
    main_frame, text="Iniciar Processamento e Salvar", command=gerar_qr_code_avancado
)
btn_processar.pack(fill=tk.X)

root.mainloop()
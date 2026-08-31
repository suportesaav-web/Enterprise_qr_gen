# Enterprise QR Gen v4.0

O **Enterprise QR Gen** é uma suíte de automação desktop corporativa desenvolvida para otimizar a criação de QR Codes personalizados, integrando links corporativos a logotipos institucionais de forma padronizada e segura.

Este projeto surgiu da necessidade de reduzir o tempo gasto na criação manual de ativos digitais para formulários e campanhas da Saavedra Tecnologia em Saúde, garantindo a identidade visual corporativa, processamento 100% offline e alta resiliência na leitura.

---

## 🚀 Novidades da Versão 4.0

- **Estrutura em Abas:**
  - **Gerador Individual:** Criação refinada de QR Codes sob demanda.
  - **Geração em Lote (Batch Generation):** Processamento simultâneo a partir de planilhas `.csv` ou listas `.txt` com barra de progresso em tempo real.
- **Paletas e Presets Rápidos:**
  - *Saavedra Oficial* (Azul corporativo `#1a365d` com fundo branco)
  - *Dark Neon* (Ciano neon `#00d2ff` com fundo grafite `#111827`)
  - *Verde Saúde* (Verde `#047857` com fundo branco)
  - *Clássico P&B* (Preto `#000000` com fundo branco)
  - *Personalizado* (Seletores livres de cores nativos do sistema)
- **Área de Transferência Integrada (Clipboard):** Botão para copiar a imagem diretamente para a área de transferência do Windows (pronto para colar em e-mails, apresentações ou documentos com `Ctrl+V`).
- **Resoluções de Exportação Customizáveis:**
  - Normal (~450px) para telas e web.
  - Alta Resolução (~1200px) para material impresso em folha A4.
  - Ultra HD (~2400px) para banners, outdoors e materiais de grande porte.
- **Múltiplos Formatos de Arquivo:**
  - Suporte nativo para exportação em `.png`, `.jpg`, `.pdf` e vetor `.svg`.
- **Suíte de Testes Automatizados:** Testes unitários com `pytest` cobrindo validação de URLs, motor de renderização, injeção de logo e geração em lote.

---

## 🛠 Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Interface Gráfica:** CustomTkinter (`customtkinter`) & Tkinter
- **Processamento Gráfico:** Pillow (`PIL`) & `qrcode` (com `ERROR_CORRECT_H`)
- **Vetorização:** `qrcode.image.svg`
- **Testes Unitários:** `pytest`
- **Compilação:** `pyinstaller`

---

## ⚙️ Como Utilizar

### Executando em Desenvolvimento:
1. Clone o repositório:
   ```bash
   git clone https://github.com/suportesaav-web/Enterprise_qr_gen.git
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o aplicativo:
   ```bash
   python qr_generator.py
   ```
4. Para executar a suíte de testes:
   ```bash
   python -m pytest
   ```

### Geração Individual:
1. Digite o link (o sistema insere `https://` automaticamente se necessário).
2. (Opcional) Selecione seu logotipo em **Procurar...**.
3. Escolha o preset de cores ou defina cores customizadas.
4. Escolha a resolução desejada.
5. Clique em **Gerar Preview**.
6. Clique em **Copiar Imagem** para a Área de Transferência ou **Salvar Arquivo** (`.png`, `.jpg`, `.pdf`, `.svg`).

### Geração em Lote:
1. Acesse a aba **Geração em Lote**.
2. Selecione um arquivo `.csv` ou `.txt` formatado como:
   ```csv
   https://saavedra.com.br/formulario1,qrcode_atendimento
   https://saavedra.com.br/pesquisa,qrcode_pesquisa_satisfacao
   ```
3. Escolha a pasta onde os arquivos gerados serão salvos.
4. Clique em **Iniciar Geração em Lote** e acompanhe a barra de progresso.

---

## 📦 Compilação do Executável (.exe)

Para gerar a versão standalone portátil:
```bash
pyinstaller --noconfirm --onedir --windowed --collect-all customtkinter qr_generator.py
```
O executável final estará localizado em `dist/qr_generator/qr_generator.exe`.

---

## 👨‍💻 Autoria & Suporte Técnico

- **Desenvolvedor:** Jonatan Severo
- 📧 **E-mail de Suporte:** [suporte.saav@saavedra.com.br](mailto:suporte.saav@saavedra.com.br)
- 💼 **LinkedIn:** [linkedin.com/in/jonatanfsevero](https://www.linkedin.com/in/jonatanfsevero/)
- 🏢 **Unidade de Negócio:** Saavedra Suporte Web

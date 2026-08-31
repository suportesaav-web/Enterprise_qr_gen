# Enterprise QR Gen v4.0 - Manual Oficial

> Documentação oficial do gerador e processador corporativo de QR Codes da Saavedra Tecnologia em Saúde.

---

## 🎯 1. Visão Geral do Produto
O **Enterprise QR Gen v4.0** é uma solução desktop desenvolvida para a criação individual e em lote de QR Codes corporativos de alta resiliência com identidade visual personalizada e segura.

### Principais Benefícios:
* **Segurança da Informação:** Processamento 100% offline e local, garantindo que nenhum link interno ou sensível trafegue em servidores de terceiros.
* **Alta Resiliência:** Nível de correção de erro máximo (`ERROR_CORRECT_H`), permitindo a inclusão de logotipos institucionais sem perda de legibilidade.
* **Área de Transferência Rápida:** Copie a imagem gerada diretamente para o clipboard do Windows para colagem ágil em e-mails e apresentações.
* **Exportação Multiformato & Resolução:** Suporte a PNG, JPG, PDF e vetores SVG com resoluções de até 2400px (Ultra HD).
* **Geração em Massa:** Motor de processamento assíncrono para conversão em lote a partir de planilhas CSV.

---

## 🚀 2. Guia de Uso (Para Usuários Finais)

Para utilizar o sistema, baixe a versão mais recente na página de Releases do repositório, extraia a pasta e execute `qr_generator.exe`.

### 2.1 Geração Individual
1. **URL de Destino:** Digite a URL no campo superior. O sistema adiciona `https://` automaticamente se omitido.
2. **Logotipo (Opcional):** Clique em "Procurar..." e selecione uma imagem PNG ou JPG corporativa.
3. **Paleta de Cores:** Selecione um dos presets institucionais (Saavedra Oficial, Dark Neon, Verde Saúde, Clássico) ou escolha cores personalizadas.
4. **Resolução:** Escolha entre Normal (~450px), Alta Resolução (~1200px) ou Ultra HD (~2400px).
5. **Preview:** Clique em **Gerar Preview** para verificar o alinhamento visual.
6. **Ações:**
   - Clique em **"Copiar Imagem"** para colar instantaneamente em outros programas via `Ctrl+V`.
   - Clique em **"Salvar Arquivo"** para salvar em formato `.png`, `.jpg`, `.pdf` ou `.svg`.

### 2.2 Geração em Lote (Batch)
1. Acesse a aba **"Geração em Lote"**.
2. Clique em **"Selecionar Arquivo..."** e escolha um arquivo CSV ou TXT contendo as URLs e nomes desejados (ex: `https://link.com,nome_do_arquivo`).
3. Clique em **"Selecionar Pasta..."** para definir o diretório onde todos os arquivos serão salvos.
4. Clique em **"Iniciar Geração em Lote"** e acompanhe o log e a barra de progresso em tempo real.

---

## ⚙️ 3. Guia de Arquitetura e Deploy (Para TI e Desenvolvedores)

A aplicação foi desenvolvida em **Python 3.12** utilizando as bibliotecas `customtkinter`, `qrcode`, `Pillow` e `pytest`.

### Executando Testes Unitários
```bash
python -m pytest
```

### Processo de Compilação (Build Executável)
Para gerar o binário executável portátil no Windows:
```bash
pyinstaller --noconfirm --onedir --windowed --name Enterprise_QR_Gen --paths src --collect-all customtkinter run.py
```
O pacote compilado estará disponível em `dist/Enterprise_QR_Gen/Enterprise_QR_Gen.exe`.

### Como Publicar uma Nova Release
1. Compacte a pasta `dist/qr_generator` gerando o arquivo `Enterprise_QR_Gen_v4.0.zip`.
2. Acesse a guia **Releases** no repositório GitHub.
3. Clique em **Draft a new release**.
4. Crie a tag `v4.0`.
5. Anexe o arquivo `.zip` e clique em **Publish release**.

---

## 🛡️ 4. Solução de Problemas (Troubleshooting)
* **Aviso do Windows SmartScreen:** Como o executável não possui certificado digital comercial pago (EV Code Signing), o Windows pode exibir um aviso. Basta clicar em "Mais Informações" -> "Executar assim mesmo".
* **Contraste de QR Code:** Certifique-se de manter contraste adequado entre a cor dos módulos (escura) e a cor de fundo (clara) para evitar dificuldades de leitura em aparelhos móveis.

---

## 👨‍💻 5. Autoria & Suporte Corporativo

<table width="80%">
  <tbody>
    <tr>
      <td width="30%" align="center">
        <img src="https://img.shields.io/badge/SAAVEDRA-Portal-DC4405?style=for-the-badge&logo=shield&logoColor=white" alt="Saavedra" /><br><br>
        <strong>Saavedra Suporte Web</strong>
      </td>
      <td width="70%" align="left">
        <strong>Desenvolvedor Principal:</strong> Jonatan Severo<br>
        📧 <strong>E-mail:</strong> <a href="mailto:suporte.saav@saavedra.com.br">suporte.saav@saavedra.com.br</a><br>
        💼 <strong>LinkedIn:</strong> <a href="https://www.linkedin.com/in/jonatanfsevero/" target="_blank">linkedin.com/in/jonatanfsevero</a><br>
        🏢 <strong>Organização:</strong> Saavedra Representações e Distribuição
      </td>
    </tr>
  </tbody>
</table>

> *Desenvolvido com excelência para uso corporativo exclusivo da Saavedra. Todos os direitos reservados.*


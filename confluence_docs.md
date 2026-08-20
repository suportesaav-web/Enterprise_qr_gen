# Enterprise QR Gen v3.0 - Manual Oficial

> Documentação oficial do gerador de QR Codes corporativos da Saavedra Tecnologia em Saúde.

---

## 🎯 1. Visão Geral do Produto
O **Enterprise QR Gen** é uma aplicação desktop desenvolvida para a criação automatizada e customizável de QR Codes institucionais. O sistema garante o uso padronizado da identidade visual da empresa, eliminando riscos de envio de links sensíveis a servidores externos e evitando marcas d'água de geradores online de terceiros.

### Principais Benefícios:
* **Segurança de Dados:** Processamento 100% offline (local).
* **Alta Resiliência:** Nível de correção de erro máximo (`ERROR_CORRECT_H`), suportando a sobreposição de logos.
* **Agilidade:** Interface moderna e visualização em tempo real (Preview).

---

## 🚀 2. Guia de Uso (Para Usuários Finais)

Para utilizar o sistema, baixe a versão mais recente na página de Releases do repositório, extraia a pasta e clique duas vezes em `qr_generator.exe`.

**Passo a passo de geração:**
1. **URL de Destino:** Digite a URL que o QR Code deverá redirecionar no campo superior. (O sistema adiciona `https://` automaticamente se esquecido).
2. **Logotipo (Opcional):** Clique em "Procurar..." e selecione um arquivo de imagem (PNG, JPG, etc).
3. **Cores:** Clique nos botões "Cor do QR" e "Cor de Fundo" para alinhar o visual à sua campanha de marketing.
4. **Gerar Preview:** Clique no botão azul para visualizar como o código ficará.
5. **Exportação:** Se o resultado estiver correto, clique no botão verde **"Salvar Imagem"** e escolha a pasta de destino.

---

## ⚙️ 3. Guia de Arquitetura e Deploy (Para TI e Desenvolvedores)

A aplicação foi construída em **Python 3** utilizando as bibliotecas `customtkinter` (UI), `qrcode` (Grid Matricial) e `Pillow` (Processamento de Imagem).

### Processo de Compilação (Build)
Para gerar um novo executável quando houverem alterações no código:
1. Abra o terminal na raiz do projeto.
2. Instale as dependências: `pip install -r requirements.txt`
3. Execute o empacotador:
   ```bash
   pyinstaller --noconfirm --onedir --windowed --collect-all customtkinter qr_generator.py
   ```
4. O aplicativo finalizado ficará disponível dentro de `dist/qr_generator/`.

### Como Publicar uma Nova Release no GitHub
Para disponibilizar atualizações para a equipe:
1. Compacte a pasta `dist/qr_generator` gerando o arquivo `qr_generator.zip`.
2. Acesse a guia **Releases** no repositório do GitHub.
3. Clique em **Draft a new release**.
4. Crie uma nova *Tag* (ex: `v3.1`).
5. Preencha o título e as notas de atualização (Changelog).
6. Arraste e solte o arquivo `qr_generator.zip` na caixa de binários ("Attach binaries").
7. Clique em **Publish release**.

---

## 🛡️ 4. Solução de Problemas (Troubleshooting)
* **Windows Defender bloqueando o aplicativo:** Como o `.exe` é gerado via PyInstaller e não possui um certificado Code Signing pago, o Windows pode marcá-lo como "Software Desconhecido". A equipe de Infraestrutura pode criar uma exceção para o caminho do arquivo via GPO ou o usuário pode clicar em "Mais Informações" -> "Executar assim mesmo" na tela do SmartScreen.
* **Logo cortando ou dificultando a leitura:** Tente gerar o QR Code com uma versão do logo que possua um ícone mais quadrado, ou diminua os espaços em branco na própria imagem original do logo.

---

## 👨‍💻 5. INFORMAÇÕES DE AUTORIA & SUPORTE TÉCNICO
Para dúvidas arquiteturais, solicitações de alterações ou suporte técnico nesta solução:
- **Desenvolvedor Principal:** Jonatan Severo
- 📧 **E-mail de Suporte:** [suporte.saav@saavedra.com.br](mailto:suporte.saav@saavedra.com.br)
- 💼 **Perfil Profissional LinkedIn:** [linkedin.com/in/jonatanfsevero](https://www.linkedin.com/in/jonatanfsevero/)
- 🏢 **Unidade de Negócio:** Saavedra Suporte Web

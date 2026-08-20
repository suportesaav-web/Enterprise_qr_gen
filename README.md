# Enterprise QR Gen v3.0

O **Enterprise QR Gen** é uma ferramenta de automação desenvolvida para otimizar a criação de QR Codes personalizados, integrando links corporativos a logotipos institucionais de forma padronizada.

Este projeto surgiu da necessidade de reduzir o tempo gasto na criação manual de ativos digitais para formulários internos da Saavedra Tecnologia em Saúde, garantindo a identidade visual e a alta resiliência do código gerado. Na versão 3.0, a interface foi completamente modernizada.

## 🚀 Funcionalidades
- **Geração Automatizada:** Criação rápida de QR Codes a partir de URLs validadas.
- **Alta Resiliência:** Configuração de correção de erro (`ERROR_CORRECT_H`) que permite a sobreposição de imagens sem perder a capacidade de leitura do QR Code.
- **Interface Moderna:** Interface gráfica (GUI) desenvolvida com `customtkinter`, suportando tema do sistema (Dark/Light mode) e oferecendo uma experiência premium.
- **Identidade Visual:** Suporte para injeção de logotipos centralizados, com redimensionamento inteligente que preserva a proporção da imagem.
- **Preview em Tempo Real:** Pré-visualização do QR Code gerado diretamente na tela do aplicativo antes de salvar.
- **Cores Customizáveis:** Seletores de cor integrados para personalizar a cor do QR Code e a cor de fundo.

## 🛠 Tecnologias Utilizadas
- **Linguagem:** Python
- **Interface Gráfica:** CustomTkinter (`customtkinter`) e Tkinter padrão.
- **Processamento de Imagem:** Pillow (PIL)
- **Geração de QR:** `qrcode` library

## 💡 Impacto no Negócio
Esta automação eliminou a dependência de geradores online de terceiros que muitas vezes adicionam marcas d'água indesejadas ou não permitem a personalização institucional, reduzindo drasticamente o tempo de processamento de formulários e garantindo a padronização dos ativos da companhia.

## ⚙️ Como Utilizar
1. Certifique-se de ter o Python instalado.
2. Instale as dependências: 
   ```bash
   pip install -r requirements.txt
   ```
3. Execute o script: 
   ```bash
   python qr_generator.py
   ```
4. Siga as instruções da interface:
   - Insira a URL desejada.
   - (Opcional) Selecione seu logotipo em "Procurar...".
   - Escolha as cores customizadas para o QR Code e o fundo.
   - Clique em **Gerar Preview** para verificar o resultado na tela.
   - Clique em **Salvar Imagem** para exportar em formato `.png`.

---

## 👨‍💻 INFORMAÇÕES DE AUTORIA & SUPORTE TÉCNICO
Para dúvidas arquiteturais, solicitações de alterações ou suporte técnico nesta solução:
- **Desenvolvedor Principal:** Jonatan Severo
- 📧 **E-mail de Suporte:** [suporte.saav@saavedra.com.br](mailto:suporte.saav@saavedra.com.br)
- 💼 **Perfil Profissional LinkedIn:** [linkedin.com/in/jonatanfsevero](https://www.linkedin.com/in/jonatanfsevero/)
- 🏢 **Unidade de Negócio:** Saavedra Suporte Web

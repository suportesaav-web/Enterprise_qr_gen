# Enterprise QR Gen

O **Enterprise QR Gen** é uma ferramenta de automação desenvolvida para otimizar a criação de QR Codes personalizados, integrando links corporativos a logotipos institucionais de forma padronizada. 

Este projeto surgiu da necessidade de reduzir o tempo gasto na criação manual de ativos digitais para formulários internos da Saavedra Tecnologia em Saúde, garantindo a identidade visual e a alta resiliência do código gerado[cite: 1].

## 🚀 Funcionalidades
- **Geração Automatizada:** Criação rápida de QR Codes a partir de URLs validadas[cite: 1].
- **Alta Resiliência:** Configuração de correção de erro (`ERROR_CORRECT_H`) que permite a sobreposição de imagens sem perder a capacidade de leitura do QR Code[cite: 1].
- **Interface Intuitiva:** Interface gráfica (GUI) desenvolvida com `tkinter` para facilitar o uso por usuários não técnicos[cite: 1].
- **Identidade Visual:** Suporte para injeção de logotipos centralizados, com redimensionamento inteligente que preserva a proporção da imagem[cite: 1].

## 🛠 Tecnologias Utilizadas
- **Linguagem:** Python[cite: 1]
- **Interface Gráfica:** Tkinter[cite: 1]
- **Processamento de Imagem:** Pillow (PIL)[cite: 1]
- **Geração de QR:** `qrcode` library[cite: 1]

## 💡 Impacto no Negócio
Esta automação eliminou a dependência de geradores online de terceiros que muitas vezes adicionam marcas d'água indesejadas ou não permitem a personalização institucional, reduzindo drasticamente o tempo de processamento de formulários e garantindo a padronização dos ativos da companhia.

## ⚙️ Como Utilizar
1. Certifique-se de ter o Python instalado.
2. Instale as dependências: `pip install qrcode pillow`
3. Execute o script: `python qrcode_saavedra.py`
4. Siga as instruções da interface: insira a URL, selecione seu logotipo (opcional) e escolha onde salvar a imagem final[cite: 1].

---
*Desenvolvido por Jonatan Filippi Severo | Especialista em Automação e Infraestrutura*

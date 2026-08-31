<!-- Enterprise QR Gen - Documentação Oficial em HTML5 -->
<header align="center">
  <img src="assets/logo_saavedra.png" alt="Logotipo Saavedra Tecnologia em Saúde" width="220" />
  <h1>Enterprise QR Gen v4.0</h1>
  <p><strong>Suíte Desktop Corporativa para Geração de QR Codes Institucionais de Alta Resiliência</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Vers%C3%A3o-4.0.0-1a365d?style=for-the-badge" alt="Versão 4.0" />
    <img src="https://img.shields.io/badge/Python-3.12%2B-blue?style=for-the-badge&logo=python" alt="Python 3.12" />
    <img src="https://img.shields.io/badge/GUI-CustomTkinter-0284c7?style=for-the-badge" alt="CustomTkinter" />
    <img src="https://img.shields.io/badge/Status-Est%C3%A1vel-success?style=for-the-badge" alt="Status Estável" />
    <img src="https://img.shields.io/badge/Testes-100%25%20Aprovados-brightgreen?style=for-the-badge&logo=pytest" alt="Pytest 100%" />
    <img src="https://img.shields.io/badge/Plataforma-Windows-0078D6?style=for-the-badge&logo=windows" alt="Windows" />
  </p>
</header>

<hr/>

<main>

  <section id="visao-geral">
    <h2>🎯 1. Visão Geral do Produto</h2>
    <article>
      <p>
        O <strong>Enterprise QR Gen</strong> é uma aplicação desktop desenvolvida para otimizar e padronizar a criação de QR Codes corporativos. A solução permite injetar links institucionais e sobrepor logotipos com cálculo automático de proporção, garantindo legibilidade perfeita e conformidade visual com as diretrizes da <em>Saavedra Tecnologia em Saúde</em>.
      </p>
      <ul>
        <li><strong>🔒 Segurança de Dados:</strong> Processamento 100% local e offline (sem envio de dados ou links para servidores de terceiros).</li>
        <li><strong>⚡ Alta Resiliência:</strong> Nível máximo de redundância (<code>ERROR_CORRECT_H</code>), permitindo sobreposição de logos e leitura em ambientes adversos.</li>
        <li><strong>📋 Clipboard do Windows:</strong> Copie o QR Code diretamente para a área de transferência em alta definição para colar em e-mails e apresentações (<code>Ctrl+V</code>).</li>
        <li><strong>📦 Geração em Massa:</strong> Processamento assíncrono em lote a partir de arquivos <code>.csv</code> ou <code>.txt</code> com barra de progresso em tempo real.</li>
      </ul>
    </article>
  </section>

  <hr/>

  <section id="estrutura-projeto">
    <h2>🏛️ 2. Arquitetura e Organização Modular</h2>
    <p>O projeto foi reestruturado seguindo as melhores práticas de Clean Code e arquitetura em camadas:</p>
    <pre><code>Enterprise_qr_gen/
├── assets/                          # Logotipos e ativos visuais estáticos
│   ├── logo_saavedra.png
│   └── qrcode_saavedra_formulario.png
├── docs/                            # Manuais técnicos e documentação oficial
│   └── confluence_docs.md
├── src/                             # Pacote principal da aplicação
│   └── enterprise_qr_gen/
│       ├── __init__.py              # Módulo de inicialização e exportações
│       ├── validators.py            # Sanitização e validação de URLs
│       ├── engine.py                # Motor de geração (PIL, SVG, Clipboard, Lote)
│       └── ui.py                    # Interface gráfica em CustomTkinter
├── tests/                           # Suíte de testes automatizados com pytest
│   ├── __init__.py
│   └── test_qr_generator.py
├── .gitignore                       # Ignora binários, caches e arquivos de release
├── README.md                        # Documentação em padrão semântico HTML5
├── requirements.txt                 # Dependências do projeto
├── run.py                           # Ponto de entrada oficial da aplicação
└── qr_generator.py                  # Wrapper para compatibilidade retroativa
</code></pre>
  </section>

  <hr/>

  <section id="paletas-e-recursos">
    <h2>🎨 3. Paletas de Cores e Resoluções</h2>
    <table>
      <thead>
        <tr>
          <th>Preset Institucional</th>
          <th>Cor do QR</th>
          <th>Cor do Fundo</th>
          <th>Aplicação Recomendada</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Saavedra Oficial</strong></td>
          <td><code>#1a365d</code> (Azul Corporativo)</td>
          <td><code>#ffffff</code> (Branco)</td>
          <td>Formulários padrão e papel timbrado</td>
        </tr>
        <tr>
          <td><strong>Dark Neon</strong></td>
          <td><code>#00d2ff</code> (Ciano Neon)</td>
          <td><code>#111827</code> (Grafite Escuro)</td>
          <td>Monitores e apresentações digitais</td>
        </tr>
        <tr>
          <td><strong>Verde Saúde</strong></td>
          <td><code>#047857</code> (Verde)</td>
          <td><code>#ffffff</code> (Branco)</td>
          <td>Campanhas clínicas e bem-estar</td>
        </tr>
        <tr>
          <td><strong>Clássico P&B</strong></td>
          <td><code>#000000</code> (Preto)</td>
          <td><code>#ffffff</code> (Branco)</td>
          <td>Impressões monocromáticas</td>
        </tr>
      </tbody>
    </table>
  </section>

  <hr/>

  <section id="guia-de-uso">
    <h2>🚀 4. Guia Rápido de Instalação e Uso</h2>
    
    <details open>
      <summary><strong>💻 Execução em Ambiente de Desenvolvimento</strong></summary>
      <br/>
      <ol>
        <li>Clone este repositório:
          <pre><code>git clone https://github.com/ojoesevero/Enterprise_qr_gen.git</code></pre>
        </li>
        <li>Instale as dependências:
          <pre><code>pip install -r requirements.txt</code></pre>
        </li>
        <li>Execute a aplicação:
          <pre><code>python run.py</code></pre>
        </li>
        <li>Execute os testes automatizados:
          <pre><code>python -m pytest</code></pre>
        </li>
      </ol>
    </details>

    <br/>

    <details>
      <summary><strong>📁 Formato do Arquivo de Lote (CSV / TXT)</strong></summary>
      <br/>
      <p>Crie um arquivo <code>.csv</code> com as URLs na primeira coluna e nomes de arquivo opcionais na segunda:</p>
      <pre><code>https://saavedra.com.br/formulario-medico,qr_formulario_medico
https://saavedra.com.br/pesquisa-satisfacao,qr_pesquisa_satisfacao
https://saavedra.com.br/atendimento,qr_suporte_web</code></pre>
    </details>
  </section>

  <hr/>

  <section id="build-e-deploy">
    <h2>📦 5. Compilação Standalone (PyInstaller)</h2>
    <p>Para gerar o executável <code>.exe</code> independente para Windows:</p>
    <pre><code>pyinstaller --noconfirm --onedir --windowed --collect-all customtkinter run.py</code></pre>
    <p>O binário final será gerado dentro da pasta <code>dist/run/run.exe</code>.</p>
  </section>

</main>

<hr/>

<footer align="center">
  <h2>👨‍💻 Autoria & Suporte Corporativo</h2>
  <div align="center">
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
  </div>
  <p><sub>Desenvolvido com excelência para uso corporativo exclusivo da Saavedra. Todos os direitos reservados.</sub></p>
</footer>

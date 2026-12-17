# =========================
# IMPORTS
# =========================

import streamlit as st
import streamlit.components.v1 as components
import requests
import base64
import html
import os
import io
from PIL import Image
# =========================
# CONFIG DA PÁGINA
# =========================

st.set_page_config(
    page_title="Portfólio - André Luiz Colombo",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# CONFIG GITHUB
# =========================

GITHUB_USERNAME = "andrelcolombo"  

# =========================
# FUNÇÃO API GITHUB
# =========================

@st.cache_data(ttl=3600)
def carregar_repos():
    url = f"https://api.github.com/users/{GITHUB_USERNAME}/repos"

    token = st.secrets.get("GITHUB_TOKEN")
    
    headers = {
        "Authorization": f"token {token}",
        "User-Agent": GITHUB_USERNAME  # Adicionado para evitar bloqueios extras
    } if token else {"User-Agent": GITHUB_USERNAME}

    try:
        # Passamos os headers com o token aqui
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            return response.json()
        else:
            return [] 
    except:
        return []
# =========================
# CAMINHO DA IMAGEM
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
caminho_imagem = os.path.join(BASE_DIR, "imagens", "minha_foto.jpeg")
caminho_logo_github = os.path.join(BASE_DIR, "imagens", "logotipo-do-github.png")
caminho_cv = os.path.join("cv", "Andre_Luiz_Colombo_Currículo.pdf")

# =========================
# FUNÇÃO PARA CONVERTER IMAGEM
# =========================

def carregar_imagem_base64(caminho):
    with open(caminho, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

img_base64 = carregar_imagem_base64(caminho_imagem)
logo_github_base64 = carregar_imagem_base64(caminho_logo_github)

# =========================
# RODAPÉ PADRÃO
# =========================

def rodape():
    st.markdown(
        """
        <div style="text-align: center; color: #888; font-size: 0.8rem; margin-top: 10px;">
            André Luiz Colombo | Especialista em Engenharia de Dados
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================
# CSS GLOBAL
# =========================

st.markdown(
    """
    <style>
        /* Limita a descrição dos repositórios a 3 linhas */
        hr {
            margin-top: 10px !important;
            margin-bottom: 15px !important;
        }
        /* Menu do topo: linha vermelha separando do conteúdo */
        [data-testid="stHeader"] {
            border-bottom: 1px solid rgba(255, 75, 75, 0.35);
        }
        /* Letra dos botões em 16px (padrão do Streamlit é 14px) */
        [data-testid="stDownloadButton"] p,
        [data-testid="stLinkButton"] p,
        [data-testid="stButton"] p {
            font-size: 1rem !important;
        }
        /* Limita a largura do conteúdo para facilitar a leitura */
        [data-testid="stMainBlockContainer"], .block-container {
            max-width: 1100px;
            margin-left: auto;
            margin-right: auto;
        }
        /* Cards padrão (mesmo estilo em todas as seções) */
        .grid-cards {
            display: grid;
            gap: 16px;
            margin-bottom: 20px;
        }
        .grid-2 { grid-template-columns: repeat(2, 1fr); }
        .grid-3 { grid-template-columns: repeat(3, 1fr); }
        @media (max-width: 750px) {
            .grid-2, .grid-3 { grid-template-columns: 1fr; }
        }
        .card {
            background-color: #262730;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #FF4B4B;
        }
        .card h4 {
            margin: 0 0 8px 0;
            padding: 0;
        }
        .card p {
            font-size: 0.9rem;
            color: #FAFAFA;
            margin: 0;
        }
        /* Cards de tecnologia (Stack) */
        .tech-card {
            display: flex;
            align-items: center;
            gap: 12px;
            background-color: #262730;
            padding: 12px 14px;
            border-radius: 10px;
            border-left: 3px solid #FF4B4B;
        }
        .tech-card img {
            width: 30px;
            height: 30px;
            object-fit: contain;
            flex-shrink: 0;
        }
        .tech-card b {
            display: block;
            color: #FAFAFA;
        }
        .tech-card span {
            display: block;
            font-size: 0.8rem;
            color: #AAAAAA;
        }
        /* Cards de repositório (página Projetos) */
        .repo-card {
            display: flex;
            flex-direction: column;
            height: 290px;
            background-color: #262730;
            border: 1px solid #31333F;
            border-left: 5px solid #FF4B4B;
            border-radius: 10px;
            padding: 18px 20px;
        }
        .repo-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #FAFAFA;
            line-height: 1.35;
            min-height: 2.7em;
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }
        .repo-badge-row {
            height: 24px;
            margin: 8px 0 4px 0;
        }
        .repo-badge {
            padding: 2px 8px;
            border-radius: 10px;
            color: white;
            font-size: 12px;
        }
        .repo-footer {
            margin-top: auto;
        }
        .repo-stats {
            font-size: 0.8rem;
            color: #AAAAAA;
            margin-bottom: 8px;
        }
        a.repo-btn {
            display: block;
            text-align: center;
            padding: 8px;
            border: 1px solid #4A4C5A;
            border-radius: 8px;
            color: #FAFAFA !important;
            text-decoration: none !important;
            font-size: 1rem;
        }
        a.repo-btn:hover {
            border-color: #FF4B4B;
            color: #FF4B4B !important;
        }
        .repo-desc-box {
            display: -webkit-box;
            -webkit-line-clamp: 3;
            -webkit-box-orient: vertical;
            overflow: hidden;
            color: #CCCCCC;
            font-size: 0.9rem;
            margin: 8px 0;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# =========================
# CSS para esconder elementos do Streamlit e o botão do GitHub
# =========================

# hide_github_icon = """
#     <style>
#     .stAppDeployButton {
#         display: none !important;
#     }
#     #MainMenu {
#         visibility: hidden;
#     }
#     footer {
#         visibility: hidden;
#     }
#     header {
#         visibility: hidden;
#     }
#     </style>
# """
#st.markdown(hide_github_icon, unsafe_allow_html=True)

def pagina_inicio():

    # =========================
    # HEADER
    # =========================

    col_foto, col_hero = st.columns([1, 4], vertical_alignment="center", gap="large")

    with col_foto:
        st.markdown(
            f"""
            <div style="
                width:170px;
                height:170px;
                border-radius:50%;
                overflow:hidden;
                margin: 0 auto;
                border: 2px solid #31333F;
                box-shadow: 0px 8px 20px rgba(0,0,0,0.4);
            ">
                <img src="data:image/jpeg;base64,{img_base64}"
                     style="
                        width:100%;
                        height:100%;
                        object-fit:cover;
                        object-position:30% 45%;
                        transform:scale(1.3);
                     ">
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_hero:
        st.title("André Luiz Colombo")
        st.subheader("Especialista em Engenharia de Dados | Databricks & Lakehouse | Liderança Técnica")

        col_cv, col_link1, col_link2, _ = st.columns([1, 1, 1, 1.5])
        with col_cv:
            try:
                with open(caminho_cv, "rb") as arquivo:
                    st.download_button(
                        label="📄 Baixar CV",
                        data=arquivo,
                        file_name="Andre_Luiz_Colombo_Curriculo.pdf",
                        mime="application/pdf",
                        type="primary",
                        use_container_width=True
                    )
            except FileNotFoundError:
                st.caption("⚠️ Arquivo do CV não encontrado")
        with col_link1:
            st.link_button("💼 LinkedIn", "https://www.linkedin.com/in/andre-luiz-colombo/", use_container_width=True)
        with col_link2:
            st.link_button("🐙 GitHub", f"https://github.com/{GITHUB_USERNAME}", use_container_width=True)

    st.write("")

    # =========================
    # RESUMO PROFISSIONAL
    # =========================

    st.write("""
    Especialista em Engenharia de Dados com atuação nos setores financeiro, segurador e de meios de pagamento,
    especializado na construção de pipelines end-to-end, da ingestão à camada analítica.

    Tenho experiência em SQL, Python (Pandas/PySpark) e arquiteturas em nuvem (AWS, Azure e Databricks),
    com foco em ETL, modelagem de dados e governança em ambientes de alta criticidade.

    Hoje atuo na liderança técnica do time de dados da CAIXA Pré-Pagos, conduzindo a modernização
    da arquitetura e a migração de estruturas e pipelines legados para o Databricks.

    Meu diferencial está em conectar engenharia de dados e negócio: entregar dados confiáveis
    e soluções escaláveis que sustentam a tomada de decisão.
    """)

    st.divider()

    # =========================
    # IMPACTO / ESPECIALIDADES
    # =========================

    st.header("🎯 Especialidades")

    st.markdown("""
    <div class="grid-cards grid-2">
        <div class="card">
            <h4>🏗️ Arquitetura de Dados</h4>
            <p>Construção de pipelines <b>End-to-End</b>, processos de <b>ETL/ELT</b> e estruturação de <b>Data Warehousing</b> robustos para suporte à decisão.</p>
        </div>
        <div class="card">
            <h4>📐 Modelagem de Data Warehousing</h4>
            <p>Expertise em <b>Star Schema</b> e modelagem voltada para performance em ferramentas de BI e Analytics.</p>
        </div>
        <div class="card">
            <h4>🔗 Integração</h4>
            <p>Conexão de dados complexos entre <b>APIs, ERPs</b> e bancos de dados relacionais, garantindo fluidez e integridade.</p>
        </div>
        <div class="card">
            <h4>🛡️ Qualidade & Automação</h4>
            <p>Foco em <b>Data Quality</b>, governança e automação de rotinas para otimizar o tempo de resposta do negócio.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # =========================
    # DIFERENCIAIS
    # =========================
    st.header("🚀 Diferenciais Estratégicos")

    st.markdown("""
    <div class="grid-cards grid-3">
        <div class="card">
            <h4>🏦 Setor Financeiro</h4>
            <p>Experiência em ambientes de alta criticidade (CAIXA Pré-Pagos, Bradesco, Itaú).</p>
        </div>
        <div class="card">
            <h4>🔄 Visão End-to-End</h4>
            <p>Domínio desde a ingestão (ETL) até a entrega do Insight (BI).</p>
        </div>
        <div class="card">
            <h4>🤖 IA & Automação</h4>
            <p>Implementação de agentes de IA e fluxos inteligentes.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
        - **Escalabilidade & Big Data:** Expertise no processamento de grandes volumes de dados, aplicando técnicas de particionamento e processamento paralelo para otimizar performance e custos em nuvem.
                
        - **Arquitetura Moderna (Data Lakehouse):** Implementação de arquiteturas que combinam a flexibilidade dos Data Lakes com a governança e performance de Data Warehouses, utilizando tecnologias como Databricks, Delta Lake e BigQuery.
                
        - **Data Pipeline End-to-End:** Capacidade de atuar em todo o ciclo de vida do dado, desde a ingestão (ETL/ELT) e orquestração de fluxos complexos até a modelagem dimensional e entrega de Dashboards estratégicos.
                
        - **Cultura de Governança e Qualidade:** Foco em garantir a integridade e a linhagem dos dados (Data Lineage), aplicando boas práticas de segurança e documentação em conformidade com as necessidades de setores regulados.
        """)

    st.divider()

    # =========================
    # POSICIONAMENTO
    # =========================

    st.header("📌 Objetivo Profissional")

    st.write("""
    Consolidar minha atuação em Arquitetura de Dados e liderança técnica, conduzindo a modernização
    de plataformas de dados para arquiteturas Lakehouse escaláveis e governadas,
    com forte impacto no negócio e suporte à tomada de decisão estratégica.
    """)

    st.divider()

    
    # =========================
    # PROJETOS EM DESTAQUE
    # =========================

    st.header("💡 Projetos em Destaque")

    st.caption("Iniciativas estratégicas onde atuei na estruturação de dados e entrega de valor para o negócio.")

    estilo_box_projeto = "background-color: #262730; padding: 20px; border-radius: 10px; border-left: 5px solid #FF4B4B; margin-bottom: 20px;"

    st.markdown(f"""
    <div style="{estilo_box_projeto}">
        <h4 style="margin: 0;">💰 Projeto Corretagem Zero - Itaú Unibanco</h4>
        <p style="font-size: 0.9rem; color: #FAFAFA; margin-top: 10px;">
            Estruturei a base de dados e desenvolvi os relatórios analíticos que sustentaram o lançamento da 
            <b>corretagem zero</b>, iniciativa estratégica que eliminou o custo de corretagem para os clientes 
            e tornou o Itaú mais competitivo no mercado.
        </p>
    </div>

    <div style="{estilo_box_projeto}">
        <h4 style="margin: 0;">🤖 Chatbot com LLM para Consumo de Dados - Bradesco Seguros</h4>
        <p style="font-size: 0.9rem; color: #FAFAFA; margin-top: 10px;">
            Atuei em parceria com cientistas de dados na criação de um chatbot corporativo baseado em <b>LLM</b>, 
            conectado à base de dados da empresa para 
            responder perguntas em linguagem natural. A solução permitia que analistas menos técnicos 
            consultassem informações diretamente, sem depender de conhecimento em SQL. Fui responsável 
            pela estruturação e organização da camada de dados utilizada pelo modelo.
        </p>
    </div>

    <div style="{estilo_box_projeto}">
        <h4 style="margin: 0;">⚙️ Infraestrutura de Power BI (Idealização e Implementação) - Bradesco Seguros</h4>
        <p style="font-size: 0.9rem; color: #FAFAFA; margin-top: 10px;">
            Idealizei e implementei do zero a infraestrutura de Power BI da área, 
            desde a configuração do ambiente em nuvem até a definição dos processos de governança. 
            Conduzi as aprovações necessárias e a articulação com times internos e externos para 
            viabilizar a implementação completa, sendo o responsável único pela solução em todas as 
            etapas, da concepção à manutenção contínua.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    
    # =========================
    # STACK
    # =========================

    st.header("🚀 Stack Tecnológica")


    stack = {
        "⚙️ Engenharia de Dados": [
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/python/python-original.svg", "Python", "ETL e Automação"),
            ("https://cdn.simpleicons.org/pandas/E70488", "Pandas", "Manipulação de Dados"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/microsoftsqlserver/microsoftsqlserver-plain.svg", "SQL Server", "Bancos Relacionais"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/postgresql/postgresql-original.svg", "PostgreSQL", "Queries Avançadas"),
            ("https://cdn.simpleicons.org/mysql/4479A1", "MySQL", "Gestão de Dados"),
            ("https://cdn.simpleicons.org/googlebigquery", "BigQuery", "Data Warehousing"),
            ("https://cdn.simpleicons.org/databricks", "Databricks", "Lakehouse e Governança"),
            ("https://cdn.simpleicons.org/apachespark", "Spark", "Processamento Distribuído"),
            ("https://delta.io/_astro/delta-lake-logo.Bqi7mgVq_Z1nYcJT.webp", "Delta Lake", "Tabelas Transacionais"),
            ("https://cdn.simpleicons.org/airbyte", "Airbyte", "Ingestão de Dados"),
            ("https://cdn.jsdelivr.net/gh/gilbarbara/logos/logos/dbt-icon.svg", "dbt", "Transformação e Modelagem"),
        ],
        "☁️ Cloud & Infra": [
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/amazonwebservices/amazonwebservices-original-wordmark.svg", "AWS", "S3, EC2 e Lambda"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/azure/azure-original.svg", "Azure", "Certificação AZ-900"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/terraform/terraform-original.svg", "Terraform", "Infraestrutura como Código"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/docker/docker-original.svg", "Docker", "Containerização"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/linux/linux-original.svg", "Linux", "Adm. de Servidores"),
            ("https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/git/git-original.svg", "Git", "Versionamento"),
        ],
        "📊 Analytics": [
            ("https://upload.wikimedia.org/wikipedia/commons/c/cf/New_Power_BI_Logo.svg", "Power BI", "Dashboards e DAX"),
            ("https://cdn.simpleicons.org/looker", "Looker", "Visualização Cloud"),
            ("https://upload.wikimedia.org/wikipedia/commons/7/73/Microsoft_Excel_2013-2019_logo.svg", "Excel", "VBA e Planilhas"),
        ],
    }

    for categoria, itens in stack.items():
        st.subheader(categoria)
        cards = "".join(
            f'<div class="tech-card"><img src="{icone}"/>'
            f'<div><b>{nome}</b><span>{desc}</span></div></div>'
            for icone, nome, desc in itens
        )
        st.markdown(f'<div class="grid-cards grid-3">{cards}</div>', unsafe_allow_html=True)

    st.divider()

    # =========================
    # QUEM É O ANDRÉ (LADO PESSOAL)
    # =========================

    st.header("👤 Entre Códigos e Cafés: Conheça o André")

    col_text, col_hobbies = st.columns([2, 1])

    with col_text:
        st.write("""
        Se você me perguntar por que escolhi a Engenharia, a resposta não começa com números, mas com **ronco de motores**. 🏎️ 
        
        Sou um apaixonado por carros desde cedo, o que me levou a cursar Engenharia de Produção para entender como grandes máquinas e processos complexos ganham vida. Essa curiosidade mecânica acabou migrando para o mundo digital: hoje, em vez de motores, eu projeto **arquiteturas de dados**.
        
        Fora do trabalho, você provavelmente vai me encontrar:
        - **Explorando novos setups:** Sou fascinado por eletrônicos e hardware. Se tem uma tecnologia nova saindo, eu quero entender como funciona.
                 
        - **No mundo dos Games:** Onde exercito minha estratégia e reflexos (e claro, admiro o trabalho de engenharia por trás dos gráficos).
                 
        - **Me atualizando:** O mundo tech não para, e minha sede por aprender coisas novas é o que me mantém em movimento.
        """)

    with col_hobbies:
        # Um pequeno card visual com ícones 
        with st.container(border=True):
            st.markdown("### Paixões & Interesses")
            st.write("🏎️ Automobilismo")
            st.write("🎮 Games")
            st.write("🔌 Gadgets & Tecnologia")
            st.write("🚀 Aprendizado Contínuo")

    st.divider()

    rodape()


# =========================
# EXPERIÊNCIA
# =========================

def pagina_experiencia():

    # =========================
    # LINHA DO TEMPO (EXPERIÊNCIA PROFISSIONAL)
    # =========================

    st.title("⏳ Trajetória Profissional")

    def timeline_item(periodo, cargo, empresa, detalhes):
        detalhes_html = "".join([f"<li style='margin-bottom: 5px;'>{item}</li>" for item in detalhes])
        
        st.markdown(f"""
            <div style="margin-left: 20px; padding-left: 20px; border-left: 2px solid #FF4B4B; position: relative; margin-bottom: 30px;">
                <div style="position: absolute; width: 12px; height: 12px; background-color: #FF4B4B; border-radius: 50%; left: -7px; top: 5px;"></div>
                <span style="font-size: 0.85rem; color: #888;">{periodo}</span>
                <h4 style="margin: 0; color: #FAFAFA;">{cargo}</h4>
                <h5 style="margin: 0; color: #FF4B4B; font-weight: normal;">{empresa}</h5>
                <ul style="font-size: 0.9rem; color: #FAFAFA; margin-top: 10px; line-height: 1.4; padding-left: 20px;">
                    {detalhes_html}
                </ul>
            </div>
        """, unsafe_allow_html=True)

    # =========================
    # EXECUÇÃO DA TIMELINE 
    # =========================
    
    timeline_item(
            "09/2026 - Atual", 
            "Especialista em Engenharia de Dados", 
            "CAIXA Pré-Pagos", 
            [
                "Controle e administração de projetos da área de dados, acompanhando escopo, prazos e entregas em conjunto com as áreas de negócio",
                "Inovação e ajuste da arquitetura de dados, conduzindo a migração de estruturas e pipelines legados para o Databricks",
                "Redesenho de fluxos de dados com redução de etapas intermediárias, simplificando o caminho entre a origem e o consumo e facilitando a manutenção",
                "Liderança do time de dados e atuação como referência técnica, apoiando decisões de arquitetura, boas práticas e desenvolvimento da equipe",
                "Participação em reuniões de alinhamento com liderança, gerentes e diretores, traduzindo demandas de negócio em soluções técnicas e direcionamento estratégico"
            ]
        )

    timeline_item(
        "11/2024 - 09/2026", 
        "Engenheiro de Dados", 
        "Bradesco Seguros", 
        [
            "Projeto e implementação de estruturas de Data Lake e Data Warehouse, organizando dados de múltiplas fontes corporativas",
            "Atuação em parceria com cientistas de dados na estruturação e organização de dados para projetos de ciência de dados e IA",
            "Construção e manutenção de pipelines de dados automatizados utilizando Python e SQL, garantindo integridade entre sistemas corporativos",
            "Documentação de processos e fluxos de dados, garantindo rastreabilidade, continuidade do conhecimento e apoio à governança da área",
            "Desenvolvimento de dashboards executivos em Power BI e modelagem de indicadores, com apoio consultivo direto às áreas de negócio"
        ]
    )

    timeline_item(
        "08/2024 - 11/2024", 
        "Analista de Dados", 
        "Netsupport", 
        [
            "Desenvolvimento e estruturação de Data Warehouse, consolidando dados de múltiplas fontes corporativas em uma base unificada",
            "Processamento de grandes volumes de dados utilizando Apache Spark em ambiente Docker, otimizando performance e escalabilidade",
            "Condução da migração de dados de plataforma legado para nova plataforma e sistema de CRM, garantindo integridade e consistência das informações",
            "Desenvolvimento de scripts em Python e SQL para automação de rotinas de extração e tratamento de dados",
            "Criação de dashboards e relatórios dinâmicos no Looker Studio para acompanhamento de KPIs"
        ]
    )

    timeline_item(
        "06/2023 - 06/2024", 
        "Engenheiro de Dados", 
        "Itaú Unibanco", 
        [
            "Desenvolvimento e manutenção de soluções escaláveis em arquitetura de nuvem AWS (S3, EC2, RDS), com foco em processamento serverless via AWS Lambda",
            "Análises avançadas em bases de dados relacionais utilizando SQL complexo, garantindo integridade, segurança e qualidade da informação",
            "Desenvolvimento de scripts em C#, Python e SQL para automação de processos internos e geração de relatórios técnicos",
            "Aprendizado e aplicação de .NET para integração com o time de engenharia, contribuindo com soluções de dados dentro do ecossistema da plataforma",
            "Entrega de incrementos de software seguindo metodologia Scrum, com controle de versão via Git/GitHub"
        ]
    )

    timeline_item(
        "04/2021 - 06/2023", 
        "Analista de Business Intelligence - Corretora", 
        "Itaú Unibanco", 
        [
            "Desenvolvimento de Data Warehouse consolidando dados de múltiplas bases, incluindo áreas terceiras, informações públicas e dados da B3",
            "Criação de dashboards dinâmicos em Power BI e Excel, transformando dados operacionais brutos em indicadores estratégicos (KPIs)",
            "Implementação de automações em VBA e Python, reduzindo tempo de processamento e eliminando erros operacionais",
            "Análise crítica de grandes volumes de dados da corretora, identificando padrões e gargalos nos processos de liquidação e custódia",
            "Estruturação de dados e desenvolvimento de relatórios para o projeto de Corretagem Zero, iniciativa estratégica que tornou o Itaú mais competitivo no mercado"
        ]
    )

    timeline_item(
        "11/2019 - 04/2021", 
        "Estagiário de Engenharia/TI", 
        "Itaú Unibanco", 
        [
            "Apoio no mapeamento e análise de processos produtivos, aplicando metodologias de engenharia para identificar oportunidades de otimização e redução de desperdícios",
            "Elaboração de planilhas de controle e relatórios de KPIs em Excel avançado, com coleta e tratamento inicial de dados",
            "Auxílio no planejamento e controle de atividades da área, colaborando na organização de cronogramas e fluxos de trabalho",
            "Participação em projetos de melhoria contínua, aplicando visão lógica e analítica da formação em Engenharia de Produção",
            "Primeiro contato com SQL Server, Python e VBA, dando início à trajetória técnica em dados"
        ]
    )

    st.divider()

    # =========================
    # FORMAÇÃO
    # =========================

    st.header("🎓 Formação Acadêmica")

    st.write("""
    🎓 Bacharelado em Engenharia de Produção  
    Universidade São Judas Tadeu  

    🎓 MBA em Data Science & Advanced Analytics  
    Impacta Tecnologia  
    
    🎓 Pós-Graduação em Engenharia de Dados (Cursando)  
    Data Science Academy      

    🎓 Formação Profissional em Análise de Dados  
    Data Science Academy  

    🎓 Formação Profissional em Ciência de Dados  
    Data Science Academy  

    🎓 Formação Profissional em Engenharia de Dados (Cursando)  
    Data Science Academy  

    """)

    rodape()


# =========================
# CERTIFICAÇÕES
# =========================

def pagina_certificacoes():


    # =========================
    # CERTIFICAÇÕES
    # =========================
   
    caminho_badge_fcd = os.path.join(BASE_DIR, "imagens", "Badge - FCD 4.0 - André Luiz Colombo.png")
    caminho_badge_fada = os.path.join(BASE_DIR, "imagens", "Badge - FADA 4.0 - André Luiz Colombo.png")

    st.title("🏅 Especializações e Certificações")

    with st.expander("🏆 Formações Principais (Master)", expanded=False):
        st.markdown("""
        - **Formação Profissional - Cientista de Dados 4.0** - *Data Science Academy* 
        - **Formação Profissional - Analista de Dados 4.0** - *Data Science Academy*
        - **Formação Profissional - Engenheiro de Dados 4.0** - *Data Science Academy* (CURSANDO)
        """)

        # col_badge1, col_badge2 = st.columns(2, gap="large")

        vazia_esq, col_badge1, col_badge2, vazia_dir = st.columns([1, 2, 2, 1])


        # Lógica para Badge FCD (PNG)

        if os.path.exists(caminho_badge_fcd):
            badge_fcd_base64 = carregar_imagem_base64(caminho_badge_fcd)
            with col_badge1: # Usa a segunda coluna
                st.markdown(f"""
                    <div style="text-align: center;">
                        <img src="data:image/png;base64,{badge_fcd_base64}" width="80%" style="border-radius: 10px; border: 1px solid #31333F;">
                        <p style="font-size: 0.8rem; color: #888; margin-top: 5px;">Cientista de Dados 4.0</p>
                    </div>
                """, unsafe_allow_html=True)

        # Lógica para Badge FADA (PNG)
        if os.path.exists(caminho_badge_fada):
            badge_fada_base64 = carregar_imagem_base64(caminho_badge_fada)
            with col_badge2: # Usa a terceira coluna
                st.markdown(f"""
                    <div style="text-align: center;">
                        <img src="data:image/png;base64,{badge_fada_base64}" width="80%" style="border-radius: 10px; border: 1px solid #31333F;">
                        <p style="font-size: 0.8rem; color: #888; margin-top: 5px;">Analista de Dados 4.0</p>
                    </div>
                """, unsafe_allow_html=True)
        else:
            col_badge2.warning("Arquivo FADA (.png) não encontrado.")

    caminho_badge_az900 = os.path.join(BASE_DIR, "imagens", "microsoft-certified-fundamentals-badge.svg")
    
    with st.expander("⚙️ Engenharia de Dados, Cloud & Automação", expanded=False):
        st.markdown("""
        - **Engenharia de Dados com Airbyte, DBT e SQL**
        - **IA Generativa e Agentes de IA Para Fluxos de Automação com Langflow e n8n**
        - **SQL Server Integration Services (SSIS)** 
        - **Build Data Pipelines** (Lakeflow / Data Engineering)
        - **Pipelines de Dados com Google BigQuery**
        - **Fundamentos de Engenharia de Dados**
        - **Databricks Get Started Days** (Data Engineering + SQL Analytics)
        - **Cloud Computing & Data Science** (Amazon SageMaker e Microsoft Fabric)
        - **Infraestrutura Como Código com Terraform, AWS, Azure e Databricks**        
        - **Modelagem, Implementação e Governança de Data Warehouses**        
        - **Databricks: lakehouse, notebooks e consultas com IA generativa**
        - **Armazenamento e Gestão de Dados com Data Lake e Data Lakehouse**
        - **PySpark e Apache Kafka Para Processamento de Dados em Batch e Streaming**
        - **Certificação AZ-900: Microsoft Azure Fundamentals**
        """)

        if os.path.exists(caminho_badge_az900):
            with open(caminho_badge_az900, "r", encoding="utf-8") as f:
                svg_content = f.read()
            svg_base64 = base64.b64encode(svg_content.encode("utf-8")).decode("utf-8")

            vazia_esq, col_badge, vazia_dir = st.columns([1, 2, 1])
            with col_badge:
                st.markdown(f"""
                    <div style="text-align: center;">
                        <img src="data:image/svg+xml;base64,{svg_base64}" width="50%" style="border-radius: 10px; border: 1px solid #31333F;">
                        <p style="font-size: 0.8rem; color: #888; margin-top: 5px;">Azure Fundamentals (AZ-900)</p>
                    </div>
                """, unsafe_allow_html=True)

    with st.expander("📊 Business Intelligence & Analytics", expanded=False):
        st.markdown("""
        - **AI/BI for Data Analysts** (Databricks)
        - **Power BI: DAX contextos e iteração**
        - **Modelagem e Análise de Dados com Power BI**
        - **Looker Studio: Visualização de Dados**
        - **Microsoft Power BI para Business Intelligence e Data Science**
        - **SQL Para Análise de Dados e Data Science**
        - **Projetos de Análise de Dados com Linguagem Python**
        - **Storytelling e Dashboards de Alto Impacto**
        """)

    with st.expander("📈 Data Science, Estatística & ML", expanded=False):
        st.markdown("""
        - **Business Analytics & Machine Learning para Projetos**
        - **Matemática e Estatística Aplicada** (Data Science, ML e IA)
        - **Data Science para Análise Multivariada de Dados**
        - **Fundamentos de Data Science e Inteligência Artificial**
        """)

    st.divider()
    
    # =========================
    # GALERIA DE CERTIFICADOS 
    # =========================


    st.subheader("📜 Galeria de Certificados")
    st.caption("Passe o mouse por cima do painel para pausar a rolagem. Clique em um certificado para expandir.")

    PASTA_CERTIFICADOS = os.path.join(BASE_DIR, "certificados")

    if not os.path.exists(PASTA_CERTIFICADOS):
        os.makedirs(PASTA_CERTIFICADOS, exist_ok=True)


    @st.cache_data(ttl=3600, show_spinner=False)
    def carregar_capas_certificados(diretorio, largura_max=700, qualidade=60):
        lista_certificados = []

        if os.path.exists(diretorio):
            extensoes_validas = (".jpg", ".jpeg")
            arquivos = [f for f in sorted(os.listdir(diretorio)) if f.lower().endswith(extensoes_validas)]

            for arquivo in arquivos:
                caminho_completo = os.path.join(diretorio, arquivo)
                try:
                    img = Image.open(caminho_completo)

                    if img.mode != "RGB":
                        img = img.convert("RGB")

                    if img.width > largura_max:
                        proporcao = largura_max / img.width
                        nova_altura = int(img.height * proporcao)
                        img = img.resize((largura_max, nova_altura), Image.LANCZOS)

                    buffer = io.BytesIO()
                    img.save(buffer, format="JPEG", quality=qualidade, optimize=True)
                    img_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
                    lista_certificados.append(img_b64)
                except Exception:
                    continue

        return lista_certificados

    with st.spinner("📜 Carregando certificados..."):
        certificados = carregar_capas_certificados(PASTA_CERTIFICADOS)

        if certificados:
            items_html = ""
            for img_b64 in certificados:
                data_uri = f"data:image/jpeg;base64,{img_b64}"
                items_html += f"""
                <div class="cert-card">
                    <div class="cert-frame-wrapper">
                        <img src="{data_uri}" class="cert-img" onclick="abrirModalPai('{data_uri}')" />
                    </div>
                </div>
                """

            carrusel_horizontal_html = f"""
            <style>
                * {{
                    box-sizing: border-box;
                    margin: 0;
                    padding: 0;
                }}
                html, body {{
                    background-color: transparent;
                    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                }}
                .horizontal-slider-container {{
                    width: 100%;
                    overflow: hidden;
                    position: relative;
                    background-color: #1e1e24;
                    border-radius: 12px;
                    border: 1px solid #31333F;
                    padding: 15px;
                    box-shadow: inset 0 0 15px rgba(0, 0, 0, 0.5);
                }}
                .horizontal-slider-track {{
                    display: flex;
                    flex-direction: row;
                    align-items: center;
                    gap: 20px;
                    width: max-content;
                    animation: scrollHorizontal 150s linear infinite;
                }}
                .horizontal-slider-container:hover .horizontal-slider-track {{
                    animation-play-state: paused;
                }}
                .cert-card {{
                    background-color: #262730;
                    border-radius: 10px;
                    padding: 10px;
                    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
                    border-left: 4px solid #FF4B4B;
                    transition: border-color 0.2s ease;
                    flex-shrink: 0;
                    width: 380px;
                }}
                .cert-card:hover {{
                    border-left-color: #00D4B1;
                }}
                .cert-frame-wrapper {{
                    width: 100%;
                    aspect-ratio: 1.414 / 1;
                    border-radius: 6px;
                    overflow: hidden;
                    background-color: #0e1117;
                    border: 1px solid #31333F;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                }}
                .cert-img {{
                    width: 100%;
                    height: 100%;
                    object-fit: contain;
                    cursor: zoom-in;
                    transition: opacity 0.15s ease;
                }}
                .cert-img:hover {{
                    opacity: 0.88;
                }}
                @keyframes scrollHorizontal {{
                    0% {{ transform: translateX(0%); }}
                    100% {{ transform: translateX(-50%); }}
                }}
            </style>

            <div class="horizontal-slider-container">
                <div class="horizontal-slider-track">
                    {items_html}
                    {items_html}
                </div>
            </div>

            <script>
                function abrirModalPai(src) {{
                    var doc = window.parent.document;

                    if (doc.getElementById('cert-modal-overlay')) {{
                        doc.getElementById('cert-modal-img').src = src;
                        return;
                    }}

                    if (!doc.getElementById('cert-modal-style')) {{
                        var style = doc.createElement('style');
                        style.id = 'cert-modal-style';
                        style.innerHTML = `
                            #cert-modal-overlay {{
                                position: fixed;
                                top: 0;
                                left: 0;
                                width: 100vw;
                                height: 100vh;
                                background-color: rgba(0, 0, 0, 0.92);
                                z-index: 999999;
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                cursor: zoom-out;
                                animation: certFadeIn 0.2s ease;
                            }}
                            @keyframes certFadeIn {{
                                from {{ opacity: 0; }}
                                to {{ opacity: 1; }}
                            }}
                            #cert-modal-img {{
                                max-width: 90vw;
                                max-height: 90vh;
                                border-radius: 8px;
                                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.6);
                                border: 2px solid #FF4B4B;
                                cursor: default;
                            }}
                            #cert-modal-close {{
                                position: absolute;
                                top: 20px;
                                right: 32px;
                                color: #FAFAFA;
                                font-size: 2.4rem;
                                font-weight: bold;
                                cursor: pointer;
                                line-height: 1;
                                user-select: none;
                            }}
                            #cert-modal-close:hover {{
                                color: #FF4B4B;
                            }}
                        `;
                        doc.head.appendChild(style);
                    }}

                    var overlay = doc.createElement('div');
                    overlay.id = 'cert-modal-overlay';
                    overlay.onclick = function() {{ fecharModalPai(); }};

                    var closeBtn = doc.createElement('span');
                    closeBtn.id = 'cert-modal-close';
                    closeBtn.innerHTML = '&times;';
                    closeBtn.onclick = function(e) {{ e.stopPropagation(); fecharModalPai(); }};

                    var img = doc.createElement('img');
                    img.id = 'cert-modal-img';
                    img.src = src;
                    img.onclick = function(e) {{ e.stopPropagation(); }};

                    overlay.appendChild(closeBtn);
                    overlay.appendChild(img);
                    doc.body.appendChild(overlay);

                    doc.addEventListener('keydown', escFecharPai);
                }}

                function fecharModalPai() {{
                    var doc = window.parent.document;
                    var overlay = doc.getElementById('cert-modal-overlay');
                    if (overlay) {{
                        overlay.remove();
                    }}
                    doc.removeEventListener('keydown', escFecharPai);
                }}

                function escFecharPai(e) {{
                    if (e.key === 'Escape') {{
                        fecharModalPai();
                    }}
                }}
            </script>
            """

            components.html(carrusel_horizontal_html, height=310, scrolling=False)
        else:
            st.warning(f"⚠️ Nenhum arquivo `.jpg`/`.jpeg` foi encontrado no diretório: `{PASTA_CERTIFICADOS}`.")
            st.info("Adicione os arquivos JPEG dos certificados na pasta `certificados`.")

    st.divider()
    rodape()

def pagina_projetos():

    # st.title("Projetos 🚀")

    st.markdown(
        f"""
        <div style="display: flex; align-items: center; gap: 15px;">
            <img src="data:image/png;base64,{logo_github_base64}" width="50px">
            <h1 style="margin: 0;">Projetos</h1>
        </div>
        <br>
        """,
        unsafe_allow_html=True
    )

    col_tit, col_btn = st.columns([2, 1])
    
    with col_tit:
        st.subheader("📂 Repositórios em Destaque")
        st.write("Abaixo estão os projetos que desenvolvi. Eles são carregados em tempo real do meu GitHub.")

    with col_btn:
        st.write("") # Espaçador para alinhar com o título
        st.link_button("🌐 Ver Perfil Completo no GitHub", f"https://github.com/{GITHUB_USERNAME}", type="secondary")
    
    st.divider()
   

    repos_excluidos = ["aulagithub", "aulateste", "aula_csharp", "desafio-git", "desafio-merge", "sistema-de-cadastro"]
    
    repos = carregar_repos()

    if repos:
        # Filtragem e Limpeza
        repos_filtrados = [
            repo for repo in repos 
            if repo["name"].lower() not in repos_excluidos 
            and not repo["fork"] 
            and repo["description"] is not None
        ]

        # Ordenar pelos mais recentes ou com mais estrelas
        repos_filtrados = sorted(repos_filtrados, key=lambda x: x['stargazers_count'], reverse=True)

        # Cards em HTML com altura fixa, todos no mesmo formato
        cards = ""
        for repo in repos_filtrados:
            nome = html.escape(repo["name"].replace("_", " ").replace("-", " "))
            desc = html.escape(repo.get("description") or "Sem descrição.")
            lang = repo.get("language")
            if lang:
                cor = "#FF4B4B" if lang == "Python" else "#0083B0"
                badge = f'<span class="repo-badge" style="background-color:{cor};">{html.escape(lang)}</span>'
            else:
                badge = ""
            # HTML sem recuo: no Markdown, linhas recuadas viram bloco de código
            cards += (
                '<div class="repo-card">'
                f'<div class="repo-title">📁 {nome}</div>'
                f'<div class="repo-badge-row">{badge}</div>'
                f'<div class="repo-desc-box"><i>{desc}</i></div>'
                '<div class="repo-footer">'
                f'<div class="repo-stats">⭐ {repo.get("stargazers_count", 0)} | 🍴 {repo.get("forks_count", 0)}</div>'
                f'<a class="repo-btn" href="{html.escape(repo["html_url"])}" target="_blank" rel="noopener">🌐 Acessar Repositório</a>'
                '</div>'
                '</div>'
            )
        st.markdown(f'<div class="grid-cards grid-2">{cards}</div>', unsafe_allow_html=True)
    else:
        st.warning("Não foi possível carregar os projetos. Verifique sua conexão ou limite da API.")

    rodape()    
    
# =========================
# CONTATO
# =========================

def pagina_contato():
    st.title("Vamos conversar? 📱")
    st.write("Fique à vontade para entrar em contato pelos canais abaixo.")

    # =========================
    # CARDS DE AÇÃO RÁPIDA
    # =========================
    
    estilo_card = """
        background-color: #262730; 
        padding: 25px 10px; 
        border-radius: 12px; 
        border-top: 4px solid #FF4B4B; 
        margin-bottom: 10px;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        text-align: center;
    """

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(f"""
            <div style="{estilo_card}">
                <img src="https://cdn.simpleicons.org/gmail/EA4335" width="45" style="margin-bottom:15px;">
                <span style="color: white; font-size: 1.25rem; font-weight: bold; display: block; width: 100%;">E-mail</span>
                <span style="color: #888; font-size: 0.85rem; display: block; width: 100%; margin-top: 5px;">Propostas formais</span>
            </div>
        """, unsafe_allow_html=True)
        st.link_button("Enviar E-mail", "mailto:andre-luiz-colombo@outlook.com", use_container_width=True)

    with col2:
        st.markdown(f"""
            <div style="{estilo_card}">
                <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/linkedin/linkedin-original.svg" width="45" style="margin-bottom:15px;">
                <span style="color: white; font-size: 1.25rem; font-weight: bold; display: block; width: 100%;">LinkedIn</span>
                <span style="color: #888; font-size: 0.85rem; display: block; width: 100%; margin-top: 5px;">Rede Profissional</span>
            </div>
        """, unsafe_allow_html=True)
        st.link_button("Ver Perfil", "https://www.linkedin.com/in/andre-luiz-colombo/", use_container_width=True)

    with col3:
        st.markdown(f"""
            <div style="{estilo_card}">
                <img src="https://cdn.simpleicons.org/whatsapp/25D366" width="45" style="margin-bottom:15px;">
                <span style="color: white; font-size: 1.25rem; font-weight: bold; display: block; width: 100%;">WhatsApp</span>
                <span style="color: #888; font-size: 0.85rem; display: block; width: 100%; margin-top: 5px;">Contato Direto</span>
            </div>
        """, unsafe_allow_html=True)
        st.link_button("Chamar agora", "https://wa.me/5511969177343", use_container_width=True)

    st.divider()

    # =========================
    # INFORMAÇÕES DETALHADAS
    # =========================
    
    _, c_info, _ = st.columns([1, 4, 1])

    with c_info:
        st.header("📍 Detalhes de Contato")
        with st.container(border=True):
     
            st.markdown(f"""
            <div style="display: flex; flex-direction: column; gap: 12px; padding: 10px;">
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/googlemaps/4285F4" width="20">
                    <span><b>Localização:</b> São Paulo, SP</span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/gmail/EA4335" width="20">
                    <span><b>E-mail:</b> <a href="mailto:andre-luiz-colombo@outlook.com" style="color: #FF4B4B; text-decoration: none;">andre-luiz-colombo@outlook.com</a></span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/linkedin/linkedin-original.svg" width="20">
                    <span><b>LinkedIn:</b> <a href="https://www.linkedin.com/in/andre-luiz-colombo/" style="color: #FF4B4B; text-decoration: none;">linkedin.com/in/andre-luiz-colombo</a></span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/whatsapp/25D366" width="20">
                    <span><b>Telefone:</b> <a href="https://wa.me/5511969177343" style="color: #FF4B4B; text-decoration: none;">(11) 96917-7343</a></span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/github/FFFFFF" width="20">
                    <span><b>GitHub:</b> <a href="https://github.com/andrelcolombo" style="color: #FF4B4B; text-decoration: none;">github.com/andrelcolombo</a></span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/databricks/FF3621" width="20">
                    <span><b>Foco Atual:</b> Engenharia de Dados, Arquitetura Lakehouse e Liderança Técnica</span>
                </div>
                <div style="display: flex; align-items: center; gap: 12px;">
                    <img src="https://cdn.simpleicons.org/python/3776AB" width="20">
                    <span><b>Stack Principal:</b> Python, SQL, Spark, Databricks, ETL/ELT & Cloud</span>
                </div>
            </div>
        """, unsafe_allow_html=True)           
            
            
            st.write("")           
            
            try:
                with open(caminho_cv, "rb") as arquivo:
                    st.download_button(
                        label="📄 Baixar Currículo (PDF)",
                        data=arquivo,
                        file_name="Andre_Luiz_Colombo_Curriculo.pdf",
                        mime="application/pdf",
                        use_container_width=True,
                        type="primary"
                    )
            except FileNotFoundError:
                st.error("Currículo não encontrado.")                
                
            st.caption("Atuando na construção de arquiteturas de dados modernas e escaláveis.")


    # Rodapé final
    rodape()

# =========================
# NAVEGAÇÃO (MENU NO TOPO)
# =========================

pagina = st.navigation(
    [
        st.Page(pagina_inicio, title="Início", icon="🏠", default=True),
        st.Page(pagina_experiencia, title="Experiência", icon="💼", url_path="experiencia"),
        st.Page(pagina_projetos, title="Projetos", icon="🗂️", url_path="projetos"),
        st.Page(pagina_certificacoes, title="Certificações", icon="🏅", url_path="certificacoes"),
        st.Page(pagina_contato, title="Contato", icon="☎️", url_path="contato"),
    ],
    position="top",
)

# =========================
# SCROLL TO TOP AO TROCAR DE PÁGINA
# =========================

if "pagina_anterior" not in st.session_state:
    st.session_state.pagina_anterior = pagina.title

if st.session_state.pagina_anterior != pagina.title:
    st.session_state.pagina_anterior = pagina.title
    components.html(
        f"""
        <!-- pagina atual: {pagina.title} -->
        <script>
            function irParaTopo() {{
                var doc = window.parent.document;
                var win = window.parent;

                win.scrollTo(0, 0);
                doc.documentElement.scrollTop = 0;
                doc.body.scrollTop = 0;

                var seletores = [
                    '[data-testid="stAppViewContainer"]',
                    '[data-testid="stMain"]',
                    '[data-testid="stAppViewBlockContainer"]',
                    'section.main',
                    '.main'
                ];
                seletores.forEach(function(sel) {{
                    var el = doc.querySelector(sel);
                    if (el) {{ el.scrollTop = 0; }}
                }});
            }}
            // As tentativas extras cobrem o conteúdo que ainda está carregando,
            // mas param assim que o visitante rola a página por conta própria.
            var doc = window.parent.document;
            var usuarioRolou = false;
            var eventos = ["wheel", "touchstart", "keydown", "mousedown"];

            function marcarRolagem() {{
                usuarioRolou = true;
                pararDeEscutar();
            }}
            function pararDeEscutar() {{
                eventos.forEach(function(ev) {{
                    doc.removeEventListener(ev, marcarRolagem, true);
                }});
            }}
            eventos.forEach(function(ev) {{
                doc.addEventListener(ev, marcarRolagem, {{ capture: true, passive: true }});
            }});

            irParaTopo();
            [100, 250, 400, 600, 900, 1200].forEach(function(delay) {{
                setTimeout(function() {{
                    if (!usuarioRolou) {{ irParaTopo(); }}
                }}, delay);
            }});
            setTimeout(pararDeEscutar, 1300);
        </script>
        """,
        height=0,
    )

pagina.run()

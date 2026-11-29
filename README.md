<div align="center">

![Header](https://capsule-render.vercel.app/api?type=waving&height=230&color=0:0F172A,45:2563EB,100:06B6D4&text=Qynuul&fontColor=FFFFFF&fontSize=64&fontAlignY=36&desc=Luis%20Henrique%20%E2%80%A2%20IA%20Aplicada%20%E2%80%A2%20Agentes%20%E2%80%A2%20Automa%C3%A7%C3%A3o&descAlignY=58&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=2800&pause=900&color=38BDF8&center=true&vCenter=true&width=760&lines=Construo+agentes+de+IA+que+rodam+em+produ%C3%A7%C3%A3o;Orquestra%C3%A7%C3%A3o+multiagente%2C+RAG+e+LLMs;Do+prot%C3%B3tipo+ao+deploy%3A+n8n%2C+Python%2C+Java+e+Docker)](https://github.com/Qynuul)

<sub>🇺🇸 *I build AI agents that run in production · multi-agent orchestration, RAG and automation*</sub>

<br>

<a href="https://www.linkedin.com/in/luisdevhenrique"><img src="https://img.shields.io/badge/LinkedIn-Conectar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="mailto:luiscosta.official@gmail.com"><img src="https://img.shields.io/badge/Gmail-Enviar_e--mail-c14438?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>
<a href="https://github.com/Qynuul?tab=followers"><img src="https://img.shields.io/github/followers/Qynuul?label=Seguir&style=for-the-badge&logo=github&color=2563EB" alt="Seguidores"></a>
<a href="https://github.com/Qynuul"><img src="https://komarev.com/ghpvc/?username=Qynuul&label=Visitas&style=for-the-badge&color=06B6D4" alt="Visitas"></a>

</div>

---

## ⚡ Em destaque

Estagiário de **Automação e IA** na **Ideal Tech Brasil** (engenharia elétrica e energia fotovoltaica). Projetei e coloquei em produção uma suíte de automações com agentes de IA que hoje é usada por todos os engenheiros da empresa.

<sub>🇺🇸 *AI/automation intern at an electrical engineering firm. I designed and shipped a suite of AI-agent automations now used by every engineer.*</sub>

<table>
<tr>
<td align="center" width="25%">

### 25 min → 48 s
geração de cada planta elétrica

</td>
<td align="center" width="25%">

### 38 projetos
aprovados na 1ª semana no ar

</td>
<td align="center" width="25%">

### 1–4 h → ~5 min
emissão diária de ART/TRT

</td>
<td align="center" width="25%">

### ~80 h/mês
liberadas por engenheiro (estimativa)

</td>
</tr>
</table>

| Sistema | O que faz |
|---|---|
| 🏗️ **FlowSolar** | Sistema multiagente que gera plantas elétricas (DXF) a partir dos dados do projeto, com dimensionamento conforme as normas. O engenheiro só revisa. |
| 📑 **FlowProcess** | Orquestrador que analisa a documentação dos projetos, completa campos faltantes e movimenta as tarefas conforme o resultado. |
| 🤖 **FlowCraft** | Serviço autônomo de RPA que emite ART/TRT em plataformas sem API. |
| 💬 **FlowContacts** | Agente de WhatsApp que informa o cliente sobre o andamento do projeto (em desenvolvimento). |

> 🔒 Código privado, de propriedade da empresa. Aqui fica a arquitetura, não os dados.

**A ideia central:** o LLM nunca decide sozinho. Regras de negócio validam e dimensionam, agentes checam cada dado, o modelo entra só onde há ambiguidade, e tudo termina em validação determinística.

```mermaid
flowchart LR
    A[📂 Dados do projeto] --> B[📐 Regras de negócio<br/>validam e dimensionam]
    B --> C[🔎 Agentes<br/>validam cada dado]
    C --> D[🧠 LLM<br/>só nos casos ambíguos]
    D --> E[✅ Validação<br/>determinística]
    E --> F[📄 Planta DXF<br/>revisão do engenheiro]
```

## 👋 Sobre mim

Fundador da **Nexus OS**, estudante de Análise e Desenvolvimento de Sistemas (**Unijorge**, conclusão em 07/2027) e de Licenciatura em Matemática (**IFBA**). Construo a camada de IA aplicada: agentes, RAG, orquestração de modelos e automação de processos, sempre com foco em colocar em produção e medir o resultado.

<sub>🇺🇸 *Founder of Nexus OS, studying Systems Analysis & Development and Mathematics Education. I build the applied-AI layer: agents, RAG, model orchestration and process automation, always aiming at production and measurable results.*</sub>

- 🔭 Aprofundando em **agentes, RAG e orquestração de LLMs** em produção
- 📐 A matemática me dá a base para entender *por que* os modelos funcionam; a engenharia me deixa colocá-los no ar
- 💬 Fale comigo sobre **IA aplicada a negócio, automação e engenharia de dados**

## 🛠️ Stack

<sub>🇺🇸 *Tech stack*</sub>

<div align="center">

[![Minha stack](https://skillicons.dev/icons?i=python,java,spring,ts,js,postgres,docker,git,github,linux&perline=10)](https://skillicons.dev)

</div>

<br>

<table>
<tr>
<td width="50%" valign="top">

#### 🧠 IA & Agentes
![Anthropic](https://img.shields.io/badge/Anthropic_API-D97757?style=flat-square&logo=anthropic&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-0F172A?style=flat-square)
![RAG](https://img.shields.io/badge/RAG-FF6F00?style=flat-square&logo=databricks&logoColor=white)
![Spring AI](https://img.shields.io/badge/Spring_AI-6DB33F?style=flat-square&logo=spring&logoColor=white)
![Multiagente](https://img.shields.io/badge/Orquestra%C3%A7%C3%A3o_multiagente-2563EB?style=flat-square)

</td>
<td width="50%" valign="top">

#### ⚙️ Automação & RPA
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![Webhooks](https://img.shields.io/badge/Webhooks_%26_REST-009688?style=flat-square&logo=fastapi&logoColor=white)
![WhatsApp](https://img.shields.io/badge/WhatsApp_API-25D366?style=flat-square&logo=whatsapp&logoColor=white)
![Slack](https://img.shields.io/badge/Slack-4A154B?style=flat-square&logo=slack&logoColor=white)
![Azure](https://img.shields.io/badge/Azure_SharePoint_%2F_Planner-0078D4?style=flat-square&logo=microsoftazure&logoColor=white)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🧰 Linguagens & Backend
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Security](https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)

</td>
<td width="50%" valign="top">

#### 🗄️ Dados & Infra
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat-square&logo=duckdb&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![DigitalOcean](https://img.shields.io/badge/DigitalOcean-0080FF?style=flat-square&logo=digitalocean&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)

</td>
</tr>
</table>

## 📊 Atividade no GitHub

<sub>🇺🇸 *GitHub activity*</sub>

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=Qynuul&show_icons=true&count_private=true&hide_border=true&bg_color=0F172A&title_color=38BDF8&icon_color=2563EB&text_color=E2E8F0" alt="Estatísticas">
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Qynuul&layout=compact&hide_border=true&bg_color=0F172A&title_color=38BDF8&text_color=E2E8F0" alt="Linguagens">

<img src="https://streak-stats.demolab.com?user=Qynuul&hide_border=true&background=0F172A&ring=2563EB&fire=06B6D4&currStreakLabel=38BDF8&sideLabels=E2E8F0&currStreakNum=E2E8F0&sideNums=E2E8F0&dates=94A3B8" alt="Sequência de commits">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=Qynuul&bg_color=0F172A&color=94A3B8&line=2563EB&point=38BDF8&area=true&hide_border=true" alt="Gráfico de contribuições">

</div>

## 🚀 Projetos públicos

<sub>🇺🇸 *Public projects*</sub>

<table>
<tr>
<td width="50%" valign="top">

### [🤖 CAIS · Nexus OS](https://github.com/Qynuul/CAIS---NEXUS-OS)

Agente de IA no WhatsApp com **RAG sobre PostgreSQL**, multi-segmento (imobiliário, construção civil, serviços). Operou em produção com clientes reais entre 2025 e 2026.

<sub>🇺🇸 *WhatsApp AI agent with RAG over PostgreSQL. Ran in production with real customers (2025–2026).*</sub>

`Java` `Spring` `n8n` `RAG` `PostgreSQL`

![](https://img.shields.io/github/last-commit/Qynuul/CAIS---NEXUS-OS?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
<td width="50%" valign="top">

### [⚡ AI-Driver ETL](https://github.com/Qynuul/AI-Driver-ETL)

Extrai dados estruturados de texto livre e classifica **intenção de compra** com Spring AI + OpenAI, automatizando a qualificação de leads.

<sub>🇺🇸 *Extracts structured data from free text and classifies purchase intent to qualify leads.*</sub>

`Java` `Spring Boot` `Spring AI` `PostgreSQL`

![](https://img.shields.io/github/last-commit/Qynuul/AI-Driver-ETL?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🌍 BioCode](https://github.com/Qynuul/bio_code)

Jogo educativo em JavaScript puro que ensina lógica de programação com missões de sustentabilidade (COP30).

<sub>🇺🇸 *Educational game teaching programming logic through sustainability missions.*</sub>

`JavaScript` `HTML5 Canvas` `CSS`

![](https://img.shields.io/github/last-commit/Qynuul/bio_code?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
<td width="50%" valign="top">

### [🏦 Bank Account](https://github.com/Qynuul/Bank-Account)

API REST bancária com **Spring Security**, JPA e arquitetura em camadas.

<sub>🇺🇸 *Banking REST API with Spring Security, JPA and a layered architecture.*</sub>

`Java` `Spring Boot` `Spring Security` `JPA`

![](https://img.shields.io/github/last-commit/Qynuul/Bank-Account?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
</tr>
</table>

<details>
<summary>📦 <b>Mais projetos / More projects</b></summary>
<br>

- **[ETL-Process](https://github.com/Qynuul/ETL-Process)**: PoC de pipeline ETL com **Spring Batch** para CSV, JSON e XML.
- **[CSV Processor](https://github.com/Qynuul/CSV-Processor)**: lê, valida e exporta CSV, separando registros válidos de inválidos.

</details>

<div align="center">

[![Todos os repositórios](https://img.shields.io/badge/Ver_todos_os_reposit%C3%B3rios-0F172A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Qynuul?tab=repositories)

</div>

## 🤖 Nexus OS · CAIS

**Fundador & Engenheiro de IA**

O **CAIS** é um agente de IA autônomo que atendeu clientes pelo **WhatsApp** com respostas personalizadas, usando arquitetura **RAG** sobre uma base própria em PostgreSQL. A mesma base serviu a segmentos diferentes (construtoras, imobiliárias, serviços) trocando apenas a base de conhecimento e as regras. O projeto foi encerrado em 2026 para eu focar na faculdade.

<sub>🇺🇸 *CAIS was an autonomous AI agent serving customers on WhatsApp with RAG over a custom PostgreSQL knowledge base. The same core served different segments by swapping only the knowledge base and rules. Wound down in 2026 to focus on university.*</sub>

```mermaid
flowchart LR
    A[📱 Cliente no WhatsApp] --> B[⚙️ n8n<br/>orquestração de fluxos]
    B --> C[☕ API Java / Spring]
    C --> D[(🐘 PostgreSQL<br/>base de conhecimento)]
    D -->|contexto recuperado| E[🧠 LLM<br/>roteamento OpenAI · Gemini Flash]
    E --> C
    C --> B
    B --> F[💬 Resposta personalizada]
```

<details>
<summary><b>🔍 Ver o que tem por baixo do capô / Under the hood</b></summary>
<br>

- 🤖 **Roteamento de modelos**: escolha dinâmica entre OpenAI e Gemini Flash por custo, latência e complexidade da requisição
- 🧠 **RAG**: base de conhecimento segmentada em PostgreSQL para reduzir alucinação
- ⚙️ **Automação**: fluxos ponta a ponta integrados via **n8n**, com webhooks e APIs REST
- 🔌 **Backend**: APIs com Java e Spring conectando o agente ao WhatsApp e aos sistemas do cliente

<sub>🇺🇸 *Dynamic model routing · segmented RAG to reduce hallucination · n8n automation · Java/Spring integrations.*</sub>

</details>

## 🤝 Vamos construir algo?

Tem um processo que dá para automatizar com IA? Uma vaga em IA aplicada? Uma ideia? Fico feliz em conversar.

<sub>🇺🇸 *Got a process that could be automated with AI? An applied-AI role? An idea? Happy to chat.*</sub>

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-luisdevhenrique-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/luisdevhenrique)
[![Gmail](https://img.shields.io/badge/Gmail-luiscosta.official-c14438?style=for-the-badge&logo=gmail&logoColor=white)](mailto:luiscosta.official@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-Qynuul-0F172A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Qynuul)

![Footer](https://capsule-render.vercel.app/api?type=waving&height=110&section=footer&color=0:0F172A,45:2563EB,100:06B6D4)

</div>

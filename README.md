<div align="center">

<a name="topo"></a>

<a href="#topo"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/lang-pt.svg" height="38" alt="PT · Português"></a>
<a href="#english"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/lang-en.svg" height="38" alt="EN · English"></a>

<br><br>

<img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/hero.svg" width="920" alt="Qynuul — Luis Henrique, Applied AI Engineer em formação">

<br><br>

<a href="#destaques"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/nav-destaques.svg" height="38" alt="Destaques"></a>
<a href="#stack"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/nav-stack.svg" height="38" alt="Stack"></a>
<a href="#projetos"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/nav-projetos.svg" height="38" alt="Projetos"></a>
<a href="#atividade"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/nav-atividade.svg" height="38" alt="Atividade"></a>
<a href="#contato"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/nav-contato.svg" height="38" alt="Contato"></a>

<br><br>

<a href="https://www.linkedin.com/in/luisdevhenrique"><img src="https://img.shields.io/badge/LinkedIn-Conectar-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="mailto:luiscosta.official@gmail.com"><img src="https://img.shields.io/badge/Gmail-Enviar_e--mail-c14438?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"></a>
<a href="https://github.com/Qynuul/applied-ai-portifoolio"><img src="https://img.shields.io/badge/Portf%C3%B3lio-Case_studies-2563EB?style=for-the-badge&logo=github&logoColor=white" alt="Portfólio"></a>

<br><br>

<a href="https://github.com/Qynuul/applied-ai-portifoolio/actions/workflows/ci.yml"><img src="https://github.com/Qynuul/applied-ai-portifoolio/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/testes-79_passando-16A34A?style=flat-square" alt="79 testes">
<img src="https://img.shields.io/badge/gate_de_alucina%C3%A7%C3%A3o-%E2%89%A4_1%25-2563EB?style=flat-square" alt="Gate de alucinação">

<sub>🇺🇸 *I ship LLM systems to production: the model reads, the code decides, and everything is tested and measured.*</sub>

</div>

---

<a name="destaques"></a>

## ⚡ Em destaque

Estagiário de **Automação e IA** na **Ideal Tech Brasil** (engenharia elétrica e energia fotovoltaica). Projetei e coloquei em produção uma suíte de sistemas com LLMs. O **FlowSolar** é usado por todos os engenheiros da empresa.

<sub>🇺🇸 *AI/automation intern at an electrical engineering firm. I designed and shipped a suite of LLM-powered systems; FlowSolar is used by every engineer in the company.*</sub>

<table>
<tr>
<td align="center" width="25%">

### 25 min → ~1 min
cada planta elétrica (DXF)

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

### ≈ US$ 0,05
de IA por tarefa (medido)

</td>
</tr>
</table>

<sub>Tempo e volume são estimativas internas da operação; custo e latência são medidos em produção. O que dá para verificar fica no [portfólio](https://github.com/Qynuul/applied-ai-portifoolio): código, 79 testes, evals e CI.</sub>

| Sistema | O que faz | Onde a IA entra |
|---|---|---|
| 🏗️ [**FlowSolar**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/03-flowsolar-planta-fv) | Da tarefa no Planner à planta elétrica DXF: lê datasheets, dimensiona strings, proteções e cabos (NBR 5410) e preenche o desenho | Haiku lê o pedido do cliente; Sonnet lê datasheets (com cache) e revisa o projeto. O cálculo é 100% código |
| 📑 [**FlowProcess**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/01-flowprocess-agente-documental) | Confere o dossiê do cliente, completa campos e move a tarefa para a fila certa | O LLM lê o que é ambíguo (documentos, fotos); um motor de regras valida e decide |
| 🤖 [**FlowCraft**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/02-flowcraft-rpa-portais) | RPA que emite ART/TRT em portais sem API, com humano no loop para anti-bot | Núcleo em Python, FastAPI e Playwright; LLM só no relatório final |
| 💬 [**ZipZop**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/04-zipzop-whatsapp) | WhatsApp oficial com consentimento (LGPD) e freio de qualidade do número | Em desenvolvimento |

**A ideia central:** o LLM nunca decide sozinho. Ele lê o que é ambíguo (PDFs, fotos, texto livre), o código valida o que ele leu, as regras de negócio calculam e decidem, e o engenheiro revisa.

```mermaid
flowchart LR
    A[📂 Documentos e<br/>dados do projeto] --> B[🧠 LLM<br/>lê e extrai JSON]
    B --> C[🔎 Validação<br/>DV de CPF · física do datasheet<br/>consenso entre fontes]
    C --> D[📐 Regras de negócio<br/>calculam e decidem]
    D --> E[🧠 LLM revisor<br/>aponta riscos, não recalcula]
    E --> F[📄 Planta DXF · tarefa roteada<br/>revisão do engenheiro]
```

<div align="center">

[![Ver o portfólio](https://img.shields.io/badge/Ver_case_studies_%E2%86%92_c%C3%B3digo%2C_testes_e_evals-0F172A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Qynuul/applied-ai-portifoolio)

<sub>código sanitizado, testes com dados sintéticos, sem dados da empresa</sub>

</div>

## 👋 Sobre mim

Estudante de Análise e Desenvolvimento de Sistemas (**Unijorge**, conclusão em 07/2027) e de Licenciatura em Matemática (**IFBA**). Construo a camada de IA aplicada (agentes, RAG, orquestração de modelos e automação de processos), sempre com foco em colocar em produção e medir o resultado.

<sub>🇺🇸 *Studying Systems Analysis & Development and Mathematics Education. I build the applied-AI layer: agents, RAG, model orchestration and process automation, always aiming at production and measurable results.*</sub>

- 🔭 Aprofundando em **evals, agentes e orquestração de LLMs** em produção
- 📐 A matemática me dá a base para entender *por que* os modelos funcionam; a engenharia me deixa colocá-los no ar
- 💬 Fale comigo sobre **IA aplicada a negócio, automação e engenharia de dados**

<a name="stack"></a>

## 🛠️ Stack

<div align="center">
<table>
<tr>
<td width="50%" valign="top">

#### 🧠 IA & LLMs
![Anthropic](https://img.shields.io/badge/Claude_API-D97757?style=flat-square&logo=anthropic&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white)
![Evals](https://img.shields.io/badge/Evals_%26_guardrails-0F172A?style=flat-square)
![RAG](https://img.shields.io/badge/RAG-FF6F00?style=flat-square&logo=databricks&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-0F172A?style=flat-square)
![Spring AI](https://img.shields.io/badge/Spring_AI-6DB33F?style=flat-square&logo=spring&logoColor=white)

</td>
<td width="50%" valign="top">

#### ⚙️ Automação & RPA
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![WhatsApp](https://img.shields.io/badge/WhatsApp_Cloud_API-25D366?style=flat-square&logo=whatsapp&logoColor=white)
![Slack](https://img.shields.io/badge/Slack-4A154B?style=flat-square&logo=slack&logoColor=white)
![Microsoft Graph](https://img.shields.io/badge/Microsoft_Graph-0078D4?style=flat-square&logo=microsoft&logoColor=white)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### 🧰 Linguagens & Backend
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white)
![Spring Security](https://img.shields.io/badge/Spring_Security-6DB33F?style=flat-square&logo=springsecurity&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)

</td>
<td width="50%" valign="top">

#### 🗄️ Dados, Infra & Qualidade
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?style=flat-square&logo=duckdb&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)

</td>
</tr>
</table>
</div>

<a name="projetos"></a>

## 🚀 Projetos públicos

<table>
<tr>
<td width="50%" valign="top">

### [🧪 Applied AI Portfolio](https://github.com/Qynuul/applied-ai-portifoolio)

Case studies dos sistemas em produção (FlowSolar, FlowProcess, FlowCraft, ZipZop), com **código sanitizado, 79 testes, eval harness e CI**.

`Claude API` `n8n` `Python` `JavaScript` `Evals`

![](https://img.shields.io/github/last-commit/Qynuul/applied-ai-portifoolio?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
<td width="50%" valign="top">

### [🤖 CAIS · Nexus OS](https://github.com/Qynuul/CAIS---NEXUS-OS)

Agente de IA no WhatsApp com **RAG sobre PostgreSQL**, multi-segmento (imobiliário, construção civil, serviços). Operou em produção com clientes reais entre 2025 e 2026; encerrado para eu focar na faculdade.

`Java` `Spring` `n8n` `RAG` `PostgreSQL`

![](https://img.shields.io/github/last-commit/Qynuul/CAIS---NEXUS-OS?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [⚡ AI-Driver ETL](https://github.com/Qynuul/AI-Driver-ETL)

Extrai dados estruturados de texto livre e classifica **intenção de compra** com Spring AI + OpenAI, automatizando a qualificação de leads.

`Java` `Spring Boot` `Spring AI` `PostgreSQL`

![](https://img.shields.io/github/last-commit/Qynuul/AI-Driver-ETL?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
<td width="50%" valign="top">

### [🏦 Bank Account](https://github.com/Qynuul/Bank-Account)

API REST bancária com **Spring Security**, JPA e arquitetura em camadas.

`Java` `Spring Boot` `Spring Security` `JPA`

![](https://img.shields.io/github/last-commit/Qynuul/Bank-Account?style=flat-square&label=%C3%BAltimo%20commit&color=2563EB&labelColor=0F172A)

</td>
</tr>
</table>

<sub>🇺🇸 *Public projects: production case studies with tests, evals and CI · WhatsApp RAG agent (ran in production 2025–2026) · lead-intent extraction · banking REST API.*</sub>

<details>
<summary>📦 <b>Mais projetos / More projects</b></summary>
<br>

- **[BioCode](https://github.com/Qynuul/bio_code)**: jogo educativo em JavaScript puro que ensina lógica de programação com missões de sustentabilidade (COP30).
- **[ETL-Process](https://github.com/Qynuul/ETL-Process)**: PoC de pipeline ETL com **Spring Batch** para CSV, JSON e XML.
- **[CSV Processor](https://github.com/Qynuul/CSV-Processor)**: lê, valida e exporta CSV, separando registros válidos de inválidos.

</details>

<details>
<summary>🔍 <b>CAIS · por baixo do capô / Under the hood</b></summary>
<br>

O **CAIS** atendeu clientes pelo **WhatsApp** com respostas personalizadas, usando **RAG** sobre uma base própria em PostgreSQL. A mesma base serviu segmentos diferentes trocando só a base de conhecimento e as regras.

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

- 🤖 **Roteamento de modelos**: escolha dinâmica entre OpenAI e Gemini Flash por custo, latência e complexidade da requisição
- 🧠 **RAG**: base de conhecimento segmentada em PostgreSQL para reduzir alucinação
- ⚙️ **Automação**: fluxos ponta a ponta via **n8n**, com webhooks e APIs REST
- 🔌 **Backend**: APIs em Java e Spring ligando o agente ao WhatsApp e aos sistemas do cliente

</details>

<a name="atividade"></a>

## 📊 Atividade no GitHub

<div align="center">

<img height="170" src="https://github-readme-stats.vercel.app/api?username=Qynuul&show_icons=true&count_private=true&hide_border=true&bg_color=0F172A&title_color=38BDF8&icon_color=2563EB&text_color=E2E8F0" alt="Estatísticas">
<img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Qynuul&layout=compact&hide_border=true&bg_color=0F172A&title_color=38BDF8&text_color=E2E8F0" alt="Linguagens">

</div>

<a name="english"></a>

## 🇺🇸 English

<div align="right"><a href="#topo"><img src="https://raw.githubusercontent.com/Qynuul/Qynuul/main/assets/back-pt.svg" height="38" alt="Voltar ao português"></a></div>

I'm an AI/automation intern at an electrical engineering firm (solar PV) in Salvador, Brazil, and I'm building toward an **Applied AI Engineer** career: LLM integration, RAG and agent orchestration, with the model reading and the code deciding.

- 🏗️ **FlowSolar:** from a Planner task to a finished electrical drawing (DXF) in ~1 minute instead of ~25; used by every engineer at the company.
- 📑 **FlowProcess:** document triage with an LLM + a deterministic rules engine; error rate reaching engineering dropped from ~20% to 0%.
- 🤖 **FlowCraft:** RPA that issues technical-responsibility records on portals without an API; 1–4 h/day down to ~5 min.
- ✅ **Evidence you can check:** [public case studies](https://github.com/Qynuul/applied-ai-portifoolio) with sanitized code, 79 tests, an eval harness with a hallucination gate (≤ 1%) and CI. Business figures are internal estimates; cost and latency are measured.

Happy to chat: [LinkedIn](https://www.linkedin.com/in/luisdevhenrique) · [luiscosta.official@gmail.com](mailto:luiscosta.official@gmail.com)

<a name="contato"></a>

## 🤝 Vamos construir algo?

Tem um processo que dá para automatizar com IA? Uma vaga em IA aplicada? Fico feliz em conversar.

<sub>🇺🇸 *Got a process that could be automated with AI? An applied-AI role? Happy to chat.*</sub>

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-luisdevhenrique-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/luisdevhenrique)
[![Gmail](https://img.shields.io/badge/Gmail-luiscosta.official-c14438?style=for-the-badge&logo=gmail&logoColor=white)](mailto:luiscosta.official@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-Qynuul-0F172A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Qynuul)

![Footer](https://capsule-render.vercel.app/api?type=waving&height=110&section=footer&color=0:0F172A,45:2563EB,100:06B6D4)

</div>

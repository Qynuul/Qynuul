<div align="center">

<a name="topo"></a>

<a href="#topo"><img src="assets/lang-pt.svg" height="32" alt="PT · português"></a>
<a href="#english"><img src="assets/lang-en.svg" height="32" alt="EN · english"></a>

<br><br>

<img src="assets/hero.svg" width="920" alt="Luis Henrique: Applied AI Engineer em formação. Pensa como filósofo, projeta como arquiteto, constrói como inventor.">

<br><br>

<a href="#pensar"><img src="assets/nav-pensar.svg" height="32" alt="01 pensar"></a>
<a href="#projetar"><img src="assets/nav-projetar.svg" height="32" alt="02 projetar"></a>
<a href="#construir"><img src="assets/nav-construir.svg" height="32" alt="03 construir"></a>
<a href="#stack"><img src="assets/nav-stack.svg" height="32" alt="04 stack"></a>
<a href="#contato"><img src="assets/nav-contato.svg" height="32" alt="05 contato"></a>

<br><br>

<img src="assets/metrics.svg" width="920" alt="25 min para ~1 min por planta DXF · 38 projetos aprovados na 1ª semana · 1–4 h para ~5 min na emissão de ART/TRT · ≈ US$ 0,05 de IA por tarefa">

<sub>Tempo e volume são estimativas internas da operação. Custo e latência são medidos em produção.<br>O que dá para conferir está no <a href="https://github.com/Qynuul/applied-ai-portifoolio">portfólio</a>: código, 79 testes, evals e CI.</sub>

<br><br>

<a href="https://github.com/Qynuul/applied-ai-portifoolio/actions/workflows/ci.yml"><img src="https://github.com/Qynuul/applied-ai-portifoolio/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
<img src="https://img.shields.io/badge/testes-79_passando-22D3EE?style=flat-square&labelColor=0F141B" alt="79 testes passando">
<img src="https://img.shields.io/badge/gate_de_alucina%C3%A7%C3%A3o-%E2%89%A4_1%25-A78BFA?style=flat-square&labelColor=0F141B" alt="Gate de alucinação ≤ 1%">

</div>

<br>

<a name="pensar"></a>
<img src="assets/h-pensar.svg" width="100%" alt="01 // pensar: princípios">

Sou estagiário de **Automação e IA** na **Ideal Tech Brasil**, uma empresa de engenharia elétrica e energia fotovoltaica em Salvador. Estudo Análise e Desenvolvimento de Sistemas na **Unijorge** (conclusão em 07/2027) e Licenciatura em Matemática no **IFBA**.

A matemática me ajuda a entender *por que* um modelo funciona. A engenharia serve para colocá-lo no ar sem que ele invente o que não sabe. Trabalho com três regras:

```text
01  o modelo lê o que é ambíguo          PDFs, fotos, texto livre
02  o código decide o que é exato        validação, cálculo, regras de negócio
03  tudo é testado e medido              evals, gate de alucinação, custo por tarefa
```

<a name="projetar"></a>
<img src="assets/h-projetar.svg" width="100%" alt="02 // projetar: arquitetura">

Todos os sistemas que construí na Ideal Tech seguem o mesmo desenho. O LLM extrai e revisa, mas quem calcula e decide é código determinístico, e o engenheiro dá a palavra final.

<div align="center">
<img src="assets/pipeline.svg" width="920" alt="Entrada → LLM lê e extrai JSON → código valida → regras de negócio decidem → LLM revisa e aponta riscos → engenheiro revisa e assina">
</div>

<a name="construir"></a>
<img src="assets/h-construir.svg" width="100%" alt="03 // construir: sistemas e projetos">

#### Em produção na Ideal Tech

| Sistema | O que faz | Onde o modelo entra |
|---|---|---|
| [**FlowSolar**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/03-flowsolar-planta-fv) | Transforma a tarefa do Planner na planta elétrica em DXF: lê datasheets, dimensiona strings, proteções e cabos (NBR 5410) e preenche o desenho. **Todos os engenheiros da empresa usam.** | O Haiku lê o pedido do cliente e o Sonnet lê os datasheets (com cache) e revisa o projeto. O cálculo é 100% código. |
| [**FlowProcess**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/01-flowprocess-agente-documental) | Confere o dossiê do cliente, completa os campos e manda a tarefa para a fila certa. Os erros que chegavam à engenharia caíram de ~20% para 0%. | O LLM lê documentos e fotos e um motor de regras valida e decide. |
| [**FlowCraft**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/02-flowcraft-rpa-portais) | RPA que emite ART/TRT em portais sem API, com um humano no loop para passar pelo anti-bot. | O núcleo é Python, FastAPI e Playwright. O LLM só escreve o relatório final. |
| [**ZipZop**](https://github.com/Qynuul/applied-ai-portifoolio/tree/main/04-zipzop-whatsapp) | WhatsApp oficial com consentimento (LGPD) e controle da qualidade do número. | `em desenvolvimento` |

#### Projetos públicos

| Projeto | Resumo | Stack |
|---|---|---|
| [**Applied AI Portfolio**](https://github.com/Qynuul/applied-ai-portifoolio) | Case studies dos sistemas acima, com código sanitizado, 79 testes, eval harness e CI. Sem dados da empresa. | `Claude API` `n8n` `Python` `Evals` |
| [**CAIS · Nexus OS**](https://github.com/Qynuul/CAIS---NEXUS-OS) | Agente de WhatsApp com RAG sobre PostgreSQL que atendia vários segmentos (imobiliário, construção, serviços). Ficou em produção com clientes reais em 2025–2026 e foi encerrado para eu focar na faculdade. | `Java` `Spring` `n8n` `RAG` |
| [**AI-Driver ETL**](https://github.com/Qynuul/AI-Driver-ETL) | Extrai dados de texto livre e classifica a intenção de compra para qualificar leads. | `Spring AI` `OpenAI` `PostgreSQL` |
| [**Bank Account**](https://github.com/Qynuul/Bank-Account) | API REST bancária em camadas. | `Spring Boot` `Spring Security` `JPA` |

<details>
<summary><b>Como o CAIS funcionava por dentro</b></summary>
<br>

A mesma base atendia segmentos diferentes: bastava trocar a base de conhecimento e as regras.

```mermaid
flowchart LR
    A[Cliente no WhatsApp] --> B[n8n · orquestração]
    B --> C[API Java / Spring]
    C --> D[(PostgreSQL · base de conhecimento)]
    D -->|contexto recuperado| E[LLM · OpenAI ou Gemini Flash]
    E --> C --> B --> F[Resposta personalizada]
```

- **Roteamento de modelos:** escolhia entre OpenAI e Gemini Flash conforme custo, latência e complexidade.
- **RAG:** uma base segmentada por cliente para reduzir alucinação.
- **Integração:** webhooks e APIs REST ligavam o agente aos sistemas do cliente.

</details>

<details>
<summary><b>Outros projetos</b></summary>
<br>

- [**BioCode**](https://github.com/Qynuul/bio_code): jogo educativo em JavaScript puro que ensina lógica de programação com missões de sustentabilidade (COP30).
- [**ETL-Process**](https://github.com/Qynuul/ETL-Process): prova de conceito de ETL com Spring Batch para CSV, JSON e XML.
- [**CSV Processor**](https://github.com/Qynuul/CSV-Processor): lê, valida e exporta CSV, separando os registros válidos dos inválidos.

</details>

<a name="stack"></a>
<img src="assets/h-ferramentas.svg" width="100%" alt="04 // ferramentas: stack">

<div align="center">
<img src="assets/stack.svg" width="920" alt="IA e LLMs: Claude API, OpenAI, Gemini, RAG, evals, MCP, Spring AI · Automação: n8n, Playwright, FastAPI, WhatsApp Cloud API, Microsoft Graph, Slack · Backend: Python, Java, Spring Boot, Spring Security, JavaScript, SQL · Dados e infra: PostgreSQL, pandas, DuckDB, Docker, Linux, GitHub Actions, pytest">
</div>

<a name="contato"></a>
<img src="assets/h-conversar.svg" width="100%" alt="05 // conversar: contato">

Tem um processo que dá para automatizar com IA ou uma vaga em IA aplicada? Fico feliz em conversar.

<div align="center">

[![LinkedIn](https://img.shields.io/badge/linkedin-luisdevhenrique-22D3EE?style=for-the-badge&logo=linkedin&logoColor=22D3EE&labelColor=0F141B)](https://www.linkedin.com/in/luisdevhenrique)
[![Email](https://img.shields.io/badge/email-luiscosta.official-22D3EE?style=for-the-badge&logo=gmail&logoColor=22D3EE&labelColor=0F141B)](mailto:luiscosta.official@gmail.com)
[![Portfólio](https://img.shields.io/badge/portf%C3%B3lio-case_studies-A78BFA?style=for-the-badge&logo=github&logoColor=A78BFA&labelColor=0F141B)](https://github.com/Qynuul/applied-ai-portifoolio)

</div>

<br>

<a name="english"></a>
<img src="assets/h-english.svg" width="100%" alt="EN // english: summary">

<div align="right"><a href="#topo"><img src="assets/lang-back.svg" height="32" alt="voltar ao português"></a></div>

I'm an AI and automation intern at a solar PV engineering firm in Salvador, Brazil, working toward a career as an **Applied AI Engineer**. My rule for LLM systems: **the model reads, the code decides, and everything is tested and measured.**

- **FlowSolar** turns a Planner task into a finished electrical drawing (DXF) in about 1 minute instead of 25. Every engineer at the company uses it.
- **FlowProcess** triages documents with an LLM plus a deterministic rules engine. The error rate reaching engineering dropped from ~20% to 0%.
- **FlowCraft** is an RPA that issues technical-responsibility records on portals that have no API, cutting 1–4 h a day down to about 5 min.
- **Evidence you can check:** the [public case studies](https://github.com/Qynuul/applied-ai-portifoolio) include sanitized code, 79 tests, an eval harness with a hallucination gate (≤ 1%) and CI. Time and volume figures are internal estimates; cost and latency are measured in production.

Reach me on [LinkedIn](https://www.linkedin.com/in/luisdevhenrique) or at [luiscosta.official@gmail.com](mailto:luiscosta.official@gmail.com).

<br>

<div align="center"><img src="assets/footer.svg" width="920" alt="o modelo lê · o código decide · o engenheiro assina"></div>

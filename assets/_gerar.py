import math, os
OUT = os.path.dirname(os.path.abspath(__file__))
MONO = "'JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
BG, PANEL, GRID, LINE = "#0A0D12", "#0F141B", "#151C25", "#243040"
TXT, MUTED, DIM = "#E6EDF3", "#8B98A8", "#4B5768"
CYAN, CYAN_D, VIO = "#22D3EE", "#0E7490", "#A78BFA"

def svg(w, h, body, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">
<title>{title}</title>
<defs>
  <pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>
  <radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="{CYAN}" stop-opacity=".18"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
</defs>
{body}
</svg>'''
def w(name, s):
    open(os.path.join(OUT, name), "w").write(s)
def card(wd, ht, grid=True):
    s = f'<rect x=".5" y=".5" width="{wd-1}" height="{ht-1}" rx="12" fill="{BG}" stroke="{LINE}"/>'
    if grid: s += f'<rect x="1" y="1" width="{wd-2}" height="{ht-2}" rx="12" fill="url(#g)" opacity=".7"/>'
    return s

# ---------- HERO ----------
W, H = 920, 330
b = card(W, H)
b += f'<circle cx="900" cy="20" r="2" fill="{DIM}"/>'
# left text
b += f'<text x="48" y="64" font-family="{MONO}" font-size="13" fill="{MUTED}">~/qynuul <tspan fill="{CYAN}">$</tspan> whoami<tspan fill="{CYAN}"> ▍<animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></tspan></text>'
b += f'<text x="46" y="118" font-family="{MONO}" font-size="42" font-weight="700" fill="{TXT}" letter-spacing="-1">Luis Henrique</text>'
b += f'<text x="48" y="148" font-family="{MONO}" font-size="15" fill="{CYAN}">Applied AI Engineer <tspan fill="{MUTED}">· em formação</tspan></text>'
lines = [("pensa", "como filósofo"), ("projeta", "como arquiteto"), ("constrói", "como inventor")]
for i, (k, v) in enumerate(lines):
    y = 196 + i * 28
    b += f'<text x="48" y="{y}" font-family="{MONO}" font-size="15" fill="{DIM}">0{i+1}</text>'
    b += f'<text x="80" y="{y}" font-family="{MONO}" font-size="15" fill="{TXT}">{k}<tspan fill="{MUTED}"> {v}</tspan></text>'
b += f'<line x1="48" y1="290" x2="470" y2="290" stroke="{LINE}"/>'
b += f'<text x="48" y="312" font-family="{MONO}" font-size="11.5" fill="{MUTED}">Salvador, BA  ·  LLMs em produção  ·  o modelo lê, o código decide</text>'
# right: core network
cx, cy = 720, 165
b += f'<circle cx="{cx}" cy="{cy}" r="150" fill="url(#glow)"/>'
for r, dash, dur, d in [(62, "2 6", 40, 1), (104, "1 9", 70, -1), (136, "14 10", 110, 1)]:
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LINE}" stroke-dasharray="{dash}"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="{360*d} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/></circle>'
labels = [("LLM", VIO), ("RAG", VIO), ("evals", CYAN), ("python", CYAN), ("n8n", CYAN), ("RPA", CYAN), ("java", CYAN), ("MCP", VIO)]
pts = []
for i, (lab, col) in enumerate(labels):
    a = math.radians(-90 + i * 45 + (12 if i % 2 else 0))
    r = 104 if i % 2 == 0 else 136
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    pts.append((x, y, lab, col, a))
for i in range(len(pts)):
    x1, y1 = pts[i][:2]; x2, y2 = pts[(i + 1) % len(pts)][:2]
    b += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{LINE}" stroke-width="1"/>'
for i, (x, y, lab, col, a) in enumerate(pts):
    b += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}" stroke-opacity=".28"/>'
    # travelling packet
    b += f'<circle r="2" fill="{col}"><animateMotion dur="{2.6+i*0.35:.2f}s" repeatCount="indefinite" path="M{x:.1f},{y:.1f} L{cx},{cy}"/><animate attributeName="opacity" values="0;1;1;0" dur="{2.6+i*0.35:.2f}s" repeatCount="indefinite"/></circle>'
for i, (x, y, lab, col, a) in enumerate(pts):
    b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{BG}" stroke="{col}" stroke-width="1.6"/>'
    lx, ly = x + 16 * math.cos(a), y + 16 * math.sin(a) + 4
    anchor = "middle" if abs(math.cos(a)) < .3 else ("start" if math.cos(a) > 0 else "end")
    b += f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-family="{MONO}" font-size="11" fill="{MUTED}">{lab}</text>'
hexp = " ".join(f"{cx+34*math.cos(math.radians(60*k-90)):.1f},{cy+34*math.sin(math.radians(60*k-90)):.1f}" for k in range(6))
b += f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{CYAN}" stroke-opacity=".5"><animate attributeName="r" values="34;70" dur="3s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".5;0" dur="3s" repeatCount="indefinite"/></circle>'
b += f'<polygon points="{hexp}" fill="{PANEL}" stroke="{CYAN}" stroke-width="1.8"/>'
b += f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{MONO}" font-size="26" font-weight="700" fill="{CYAN}">Q</text>'
b += f'<text x="{cx}" y="{cy+58}" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{DIM}">NÚCLEO</text>'
w("hero.svg", svg(W, H, b, "Luis Henrique — Applied AI Engineer em formação. Pensa como filósofo, projeta como arquiteto, constrói como inventor."))

# ---------- METRICS ----------
W, H = 920, 132
b = card(W, H, grid=False)
items = [("25min → ~1min", "por planta elétrica (DXF)"), ("38 projetos", "aprovados na 1ª semana"), ("1–4h → ~5min", "emissão diária de ART/TRT"), ("≈ US$ 0,05", "de IA por tarefa · medido")]
cw = W / 4
for i, (n, l) in enumerate(items):
    x = i * cw + 28
    if i: b += f'<line x1="{i*cw}" y1="24" x2="{i*cw}" y2="{H-24}" stroke="{LINE}"/>'
    b += f'<text x="{x}" y="40" font-family="{MONO}" font-size="11" fill="{DIM}">0{i+1}</text>'
    b += f'<text x="{x}" y="78" font-family="{MONO}" font-size="22" font-weight="700" fill="{CYAN if i<3 else VIO}">{n}</text>'
    b += f'<text x="{x}" y="104" font-family="{SANS}" font-size="13" fill="{MUTED}">{l}</text>'
w("metrics.svg", svg(W, H, b, "25 min para ~1 min por planta DXF; 38 projetos aprovados na primeira semana; 1–4 h para ~5 min na emissão de ART/TRT; cerca de US$ 0,05 de IA por tarefa."))

# ---------- PIPELINE ----------
W, H = 920, 250
b = card(W, H)
b += f'<text x="32" y="44" font-family="{MONO}" font-size="16" font-weight="700" fill="{TXT}">o modelo lê<tspan fill="{VIO}">.</tspan> o código decide<tspan fill="{CYAN}">.</tspan></text>'
b += f'<text x="888" y="44" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">arquitetura comum · FlowSolar · FlowProcess</text>'
steps = [("entrada", "PDFs, fotos,", "texto livre", TXT), ("LLM lê", "extrai JSON", "estruturado", VIO), ("valida", "DV de CPF, física", "do datasheet", CYAN), ("decide", "regras de negócio", "NBR 5410", CYAN), ("LLM revisa", "aponta riscos,", "não recalcula", VIO), ("engenheiro", "revisa e", "assina", TXT)]
bw, gap, x0, y0, bh = 128, 16, 32, 78, 112
for i, (t, s1, s2, col) in enumerate(steps):
    x = x0 + i * (bw + gap)
    b += f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="8" fill="{PANEL}" stroke="{col}" stroke-opacity="{.9 if col!=TXT else .35}"/>'
    b += f'<text x="{x+14}" y="{y0+24}" font-family="{MONO}" font-size="10.5" fill="{DIM}">0{i+1}</text>'
    b += f'<text x="{x+14}" y="{y0+52}" font-family="{MONO}" font-size="14" font-weight="700" fill="{col}">{t}</text>'
    b += f'<text x="{x+14}" y="{y0+76}" font-family="{SANS}" font-size="11.5" fill="{MUTED}">{s1}</text>'
    b += f'<text x="{x+14}" y="{y0+92}" font-family="{SANS}" font-size="11.5" fill="{MUTED}">{s2}</text>'
    if i < len(steps) - 1:
        ax = x + bw + 2; ay = y0 + bh / 2
        b += f'<path d="M{ax} {ay} h{gap-6} m-4 -4 l4 4 l-4 4" fill="none" stroke="{DIM}" stroke-width="1.4"/>'
b += f'<circle cx="38" cy="222" r="4" fill="none" stroke="{VIO}" stroke-width="1.6"/><text x="50" y="226" font-family="{MONO}" font-size="11" fill="{MUTED}">modelo: lê o que é ambíguo</text>'
b += f'<circle cx="268" cy="222" r="4" fill="none" stroke="{CYAN}" stroke-width="1.6"/><text x="280" y="226" font-family="{MONO}" font-size="11" fill="{MUTED}">código: valida, calcula e decide</text>'
b += f'<text x="888" y="226" text-anchor="end" font-family="{MONO}" font-size="11" fill="{DIM}">o LLM nunca decide sozinho</text>'
w("pipeline.svg", svg(W, H, b, "Pipeline: entrada, LLM lê e extrai JSON, código valida, regras de negócio decidem, LLM revisa e aponta riscos, engenheiro revisa e assina."))

# ---------- STACK ----------
cols = [("ia &amp; llms", VIO, ["Claude API", "OpenAI · Gemini", "RAG", "evals &amp; guardrails", "MCP", "Spring AI"]),
        ("automação &amp; rpa", CYAN, ["n8n", "Playwright", "FastAPI", "WhatsApp Cloud API", "Microsoft Graph", "Slack"]),
        ("backend", CYAN, ["Python", "Java · Spring Boot", "Spring Security", "JavaScript", "SQL"]),
        ("dados &amp; infra", CYAN, ["PostgreSQL", "pandas · DuckDB", "Docker · Linux", "GitHub Actions", "pytest"])]
W, H = 920, 240
b = card(W, H)
cw = (W - 32) / 4
for i, (t, col, its) in enumerate(cols):
    x = 32 + i * cw
    b += f'<text x="{x}" y="46" font-family="{MONO}" font-size="12" fill="{col}">// {t}</text>'
    b += f'<line x1="{x}" y1="58" x2="{x+cw-36}" y2="58" stroke="{LINE}"/>'
    for j, it in enumerate(its):
        b += f'<text x="{x}" y="{86+j*25}" font-family="{MONO}" font-size="13" fill="{TXT}"><tspan fill="{DIM}">▸ </tspan>{it}</text>'
alt = "Stack — " + "; ".join(f"{t}: {', '.join(its)}" for t, _, its in cols)
w("stack.svg", svg(W, H, b, alt))

# ---------- SECTION HEADERS ----------
def header(fname, num, word, sub):
    W, H = 920, 48
    b = f'<text x="0" y="30" font-family="{MONO}" font-size="20" font-weight="700" fill="{TXT}"><tspan fill="{CYAN}">{num}</tspan><tspan fill="{DIM}"> // </tspan>{word}</text>'
    tx = 18 + len(f"{num} // {word}") * 12.2
    b += f'<line x1="{tx}" y1="24" x2="{W-len(sub)*7-20}" y2="24" stroke="{LINE}"/>'
    b += f'<circle cx="{tx}" cy="24" r="2.5" fill="{CYAN}"/>'
    b += f'<text x="{W}" y="28" text-anchor="end" font-family="{MONO}" font-size="12" fill="{MUTED}">{sub}</text>'
    w(fname, svg(W, H, b, f"{num} {word} — {sub}"))
header("h-pensar.svg", "01", "pensar", "princípios")
header("h-projetar.svg", "02", "projetar", "arquitetura")
header("h-construir.svg", "03", "construir", "sistemas e projetos")
header("h-ferramentas.svg", "04", "ferramentas", "stack")
header("h-conversar.svg", "05", "conversar", "contato")
header("h-english.svg", "EN", "english", "summary")

# ---------- PILLS ----------
def pill(fname, label, active=False, num=None):
    tw = len(label) * 7.8 + (len(num) * 7.8 + 10 if num else 0)
    W, H = int(tw + 32), 32
    stroke = CYAN if active else LINE
    b = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{PANEL if not active else "#0B1C22"}" stroke="{stroke}"/>'
    t = (f'<tspan fill="{CYAN}">{num}</tspan> ' if num else "") + label
    b += f'<text x="16" y="20.5" font-family="{MONO}" font-size="13" fill="{TXT if active else MUTED}">{t}</text>'
    w(fname, svg(W, H, b, label))
pill("lang-pt.svg", "PT · português", active=True)
pill("lang-en.svg", "EN · english")
pill("lang-back.svg", "↑ voltar ao português")
for n, word in [("01", "pensar"), ("02", "projetar"), ("03", "construir"), ("04", "stack"), ("05", "contato")]:
    pill(f"nav-{word}.svg", word, num=n)

# ---------- FOOTER ----------
W, H = 920, 70
b = f'<line x1="0" y1="24" x2="{W}" y2="24" stroke="{LINE}"/>'
for k, x in enumerate(range(0, W + 1, 92)):
    b += f'<circle cx="{x}" cy="24" r="{3 if k%5==0 else 1.8}" fill="{CYAN if k%5==0 else DIM}"/>'
b += f'<text x="{W/2}" y="56" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">o modelo lê <tspan fill="{DIM}">·</tspan> o código decide <tspan fill="{DIM}">·</tspan> o engenheiro assina</text>'
w("footer.svg", svg(W, H, b, "o modelo lê, o código decide, o engenheiro assina"))
print(sorted(os.listdir(OUT)))

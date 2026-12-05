"""Identidade visual do painel, inspirada no Google Site da equipe (Projeto 3 | Equipe 2).

Reúne CSS, barra de navegação, faixa de título e rodapé. Fonte e cores básicas ficam em
.streamlit/config.toml. A imagem da faixa é painel/assets/capa.svg; para usar uma foto, salve
capa.jpg, capa.jpeg, capa.png ou capa.webp na mesma pasta (a foto tem prioridade sobre o SVG).
"""
from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

ASSETS = Path(__file__).parent / "assets"
MIME = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png", ".webp": "image/webp", ".svg": "image/svg+xml"}

CSS = """
<style>
:root { --barra: #1c1c1c; --claro: #f9f9f9; --marinho: #082b55; --azul: #0b62ad; --linha: #c9d5e3; }

/* página: sem barra lateral, largura parecida com a do site */
[data-testid="stMain"] { overflow-x: clip; }
[data-testid="stElementContainer"]:has(style) { display: none; }
[data-testid="stLayoutWrapper"]:has(> .st-key-nexus_nav) { display: contents; }
[data-testid="stMainBlockContainer"] { max-width: 1320px; padding-top: 56px; padding-bottom: 0; }
[data-testid="stHeader"] { background: transparent; height: 56px; pointer-events: none; }
[data-testid="stHeader"] button, [data-testid="stHeader"] [data-testid="stStatusWidget"] { pointer-events: auto; }
[data-testid="stHeader"] button, [data-testid="stHeader"] svg,
[data-testid="stHeader"] [data-testid="stStatusWidget"] { color: var(--claro); }
/* Streamlit Cloud injeta uma barra (Fork/GitHub) de largura total no cabeçalho, acima do menu:
   ela capturava os cliques nas guias. Deixa a barra transparente aos cliques e esconde os botões dela. */
[data-testid="stToolbar"], [data-testid="stToolbar"] * { pointer-events: none !important; }
[data-testid="stToolbarActions"] { display: none !important; }

/* barra superior preta, fixa, com as guias */
.st-key-nexus_nav {
    position: fixed; inset: 0 0 auto 0; z-index: 1000; height: 56px; width: 100%;
    background: var(--barra); padding: 0 72px 0 32px; gap: 1.35rem;
    flex-wrap: nowrap; align-items: center; overflow-x: auto; overflow-y: hidden; scrollbar-width: thin;
}
.st-key-nexus_nav > * { flex: 0 0 auto; width: auto; }
.st-key-nexus_nav > :first-child { margin-right: auto; }
.st-key-nexus_nav [data-testid="stMarkdownContainer"] p { margin: 0; }
.st-key-nexus_nav [data-testid="stMarkdownContainer"] { margin-bottom: 0; }
.nexus-marca { display: flex; align-items: center; gap: .7rem; color: var(--claro); font-size: 1.18rem; white-space: nowrap; }
.nexus-marca i { position: relative; display: inline-block; width: 26px; height: 26px; }
.nexus-marca i::before, .nexus-marca i::after { content: ""; position: absolute; background: #1f86d8; border-radius: 3px; }
.nexus-marca i::before { left: 8px; top: 0; width: 10px; height: 26px; }
.nexus-marca i::after { left: 0; top: 8px; width: 26px; height: 10px; }
.st-key-nexus_nav button {
    background: transparent !important; border: 0 !important; box-shadow: none !important;
    padding: 0 !important; min-height: 2rem; color: var(--claro) !important; border-radius: 0;
}
.st-key-nexus_nav button p { font-size: .95rem; font-weight: 400; white-space: nowrap; }
.st-key-nexus_nav button[kind="primary"] p { font-weight: 700; }
.st-key-nexus_nav button:hover p { text-decoration: underline; text-underline-offset: 5px; }
.st-key-nexus_nav button:focus-visible { outline: 2px solid #fff !important; outline-offset: 3px; }

/* faixa de título com imagem, de ponta a ponta */
.nexus-capa {
    margin: -1px calc(50% - 50vw) 1.4rem; min-height: 250px; padding: 2.6rem 1.5rem;
    display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
    background: linear-gradient(rgba(8, 24, 48, .5), rgba(8, 24, 48, .5)), var(--capa) center / cover no-repeat var(--marinho);
}
.nexus-capa.alta { min-height: 340px; }
.nexus-capa h1 { color: var(--claro) !important; font-size: clamp(2.1rem, 4.6vw, 3.7rem) !important; font-weight: 700; line-height: 1.15; padding: 0; margin: 0 0 .7rem; }
.nexus-capa p { color: #f3f3f3; font-size: clamp(1.02rem, 1.7vw, 1.3rem); font-weight: 700; max-width: 46rem; margin: 0; line-height: 1.45; }

/* títulos e blocos */
h2, h3, h4, h5 { color: var(--marinho); font-weight: 700; }
[data-testid="stMarkdownContainer"] h5 { font-size: 1.4rem; line-height: 1.3; }
[data-testid="stMetric"], [data-testid="stExpander"] details { background: #fff; border: 1px solid var(--linha); border-radius: 6px; }
[data-testid="stMetric"] { padding: .8rem 1rem; border-top: 5px solid var(--marinho); }
.nexus-cartao { border: 1px solid var(--linha); border-top: 6px solid var(--marinho); border-radius: 6px;
    padding: 16px 18px; height: 100%; background: #fff; text-align: center; }

/* abas internas: faixa azul-marinho com texto branco */
[data-testid="stTabs"] [role="tablist"] { background: var(--marinho); padding: 0 1.2rem; gap: 1.6rem; border-radius: 6px 6px 0 0; }
[data-testid="stTabs"] [role="tab"] { height: 3rem; background: transparent; }
[data-testid="stTabs"] [role="tab"], [data-testid="stTabs"] [role="tab"] p { color: #dfe8f2 !important; }
[data-testid="stTabs"] [role="tab"] p { font-size: 1.02rem; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] p { color: #fff !important; font-weight: 700; }
[data-testid="stTabs"] [data-baseweb="tab-highlight"], [data-testid="stTabs"] .react-aria-SelectionIndicator { background: #39a9ff !important; height: 4px; }
[data-testid="stTabs"] [data-baseweb="tab-border"] { display: none; }


.nexus-rodape { color: #f3f3f3; margin: 2.5rem calc(50% - 50vw) 0; padding: 1.6rem 2rem; background: var(--marinho); text-align: center; font-size: .92rem; line-height: 1.6; }
@media (max-width: 700px) {
    .st-key-nexus_nav { padding-left: 14px; gap: 1rem; }
    .nexus-capa { min-height: 190px; padding: 1.8rem 1.2rem; }
}
</style>
"""


@st.cache_data(show_spinner=False)
def _data_uri(caminho: str, mtime: float) -> str:
    arq = Path(caminho)
    return f"data:{MIME[arq.suffix]};base64,{base64.b64encode(arq.read_bytes()).decode()}"


def aplica():
    st.markdown(CSS, unsafe_allow_html=True)
    for sufixo in (".jpg", ".jpeg", ".png", ".webp", ".svg"):
        arq = ASSETS / f"capa{sufixo}"
        if arq.exists():
            uri = _data_uri(str(arq), arq.stat().st_mtime)
            st.markdown(f"<style>:root {{ --capa: url('{uri}'); }}</style>", unsafe_allow_html=True)
            break


def cabecalho(titulo: str, descricao: str, alta: bool = False):
    st.markdown(f"<div class='nexus-capa{' alta' if alta else ''}'><h1>{titulo}</h1><p>{descricao}</p></div>",
                unsafe_allow_html=True)


def barra(paginas: tuple[str, ...] = (), atual: str | None = None) -> str | None:
    """Barra superior. Devolve a página clicada, "Sair" ou None."""
    clicada = None
    with st.container(key="nexus_nav", horizontal=True):
        st.markdown("<div class='nexus-marca'><i></i>Nexus Data | Equipe 2</div>", unsafe_allow_html=True, width="content")
        for p in paginas:
            if st.button(p, key=f"nav_{p}", type="primary" if p == atual else "secondary"):
                clicada = p
        if paginas and st.button("Sair", key="nav_sair"):
            clicada = "Sair"
    return clicada


def rodape(html: str):
    st.markdown(f"<div class='nexus-rodape'>{html}</div>", unsafe_allow_html=True)

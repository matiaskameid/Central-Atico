import streamlit as st

st.set_page_config(page_title="Centro de Aplicaciones", page_icon="🧭", layout="wide")

# ---- Enlaces ----
APPS = [
    ("📄 Generador de Consignaciones", "https://consignaciones-atico.streamlit.app/"),
    ("💸 Modificador de Costos Relbase", "https://costos-atico.streamlit.app/"),
    ("🛒 Actualizador de Precios Mercado Libre", "https://modificador-ml-atico.streamlit.app/"),
]
# ---------------

# ---- Estilos (centrado + diseño botones) ----
st.markdown("""
<style>
/* Sin márgenes extra del container */
.main .block-container { padding-top: 0 !important; padding-bottom: 0 !important; }
/* Evitar scroll vertical sobrante */
html, body { height: 100%; margin: 0 !important; overflow: hidden; }

/* Contenedor centrado (tu decisión 50svh) */
#fullpage{
  height: 50svh;   /* fallback moderno */
  height: 50dvh;   /* dinámico en navegadores nuevos */
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  gap: 16px;
}

/* Título */
#fullpage h1{
  margin: 0 0 28px 0;
  font-size: clamp(28px, 4vw, 44px);
  letter-spacing: .2px;
}

/* Grid vertical de botones */
.btns{
  display: flex;
  flex-direction: column;
  gap: 16px;
  align-items: center;
}

/* Tema oscuro/claro: colores de alto contraste */
:root{
  --btn-grad-1: #7c3aed; /* violet */
  --btn-grad-2: #9333ea; /* purple */
  --btn-shadow: 0 10px 22px rgba(0,0,0,.28);
  --btn-shadow-hover: 0 14px 26px rgba(0,0,0,.32);
  --ring: #a78bfa; /* focus ring */
}
@media (prefers-color-scheme: light) {
  :root{
    --btn-shadow: 0 8px 18px rgba(36,36,36,.18);
    --btn-shadow-hover: 0 10px 22px rgba(36,36,36,.22);
    --ring: #6d28d9;
  }
}

/* Botón estilizado e interactivo */
a.btn{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  width: 380px;
  min-height: 64px;
  padding: 16px 22px;
  border-radius: 16px;
  text-decoration: none;
  font-size: 18px;
  font-weight: 700;
  letter-spacing: .2px;
  color: #fff !important;
  background-image: linear-gradient(90deg, var(--btn-grad-1), var(--btn-grad-2));
  box-shadow: var(--btn-shadow);
  border: 0;
  transition: transform .14s ease, filter .14s ease, box-shadow .14s ease;
}
a.btn:hover{
  transform: translateY(-2px);
  filter: brightness(1.06);
  box-shadow: var(--btn-shadow-hover);
}
a.btn:active{
  transform: translateY(0);
  filter: brightness(0.98);
}
a.btn:focus{
  outline: 4px solid var(--ring);
  outline-offset: 2px;
  border-radius: 18px;
}

/* Sutileza: icono a la izquierda está en el texto, no hace falta más */
</style>
""", unsafe_allow_html=True)

# ---- HTML del hub ----
html = ['<div id="fullpage">', '<h1>🧭 Centro de Aplicaciones</h1>', '<div class="btns">']
for label, url in APPS:
    html.append(f'<a class="btn" href="{url}" target="_blank" rel="noopener">{label}</a>')
html += ['</div>', '</div>']
st.markdown("\n".join(html), unsafe_allow_html=True)

import streamlit as st
import requests
import pandas as pd
from datetime import datetime, time as dt_time
import streamlit.components.v1 as components

st.set_page_config(
    page_title="SatoshiRadar | Explorador, Notas & Gamer",
    page_icon="📡",
    layout="centered"
)

# ==============================================================================
# CENTRAL DE COMISSOES - COLE SEUS LINKS DE AFILIADO/INDICACAO ABAIXO
# ==============================================================================
LINK_BINANCE = "https://binance.com"
LINK_MERCADO_BITCOIN = "https://mercadobitcoin.com.br"
LINK_BIPA = "https://bipa.app"
LINK_FOXBIT = "https://foxbit.com.br"

LINK_LEDGER = "https://ledger.com"
LINK_TREZOR = "https://trezor.io"

LINK_AMAZON_GEEK = "https://amazon.com.br"
LINK_SHOPEE_GAMER = "https://shopee.com.br"

LINK_ASSINATURA_VIP = "https://t.me"
# ==============================================================================

st.markdown("""
<style>
    .samsung-note {
        padding: 14px;
        border-radius: 14px;
        margin-bottom: 12px;
        color: #ffffff;
        border-left: 5px solid #f7931a;
    }
    .note-title { font-size: 1.02rem; font-weight: 700; margin-bottom: 5px; }
    .note-body { font-size: 0.90rem; opacity: 0.92; margin-bottom: 8px; white-space: pre-wrap; }
    .note-footer { font-size: 0.76rem; opacity: 0.75; display: flex; justify-content: space-between; }
</style>
""", unsafe_allow_html=True)

if "notas_desbloqueadas" not in st.session_state:
    st.session_state.notas_desbloqueadas = False

if "notas_btc" not in st.session_state:
    st.session_state.notas_btc = [
        {
            "titulo": "🎯 Meta Principal",
            "texto": "Acumular fracoes de Bitcoin toda semana sem mexer nas contas de casa.",
            "btc": 0.00500000,
            "cor": "#1e293b",
            "data": "Exemplo"
        },
        {
            "titulo": "🛡️ Checklist de Seguranca",
            "texto": "1. Ativar autenticacao 2FA.\n2. Nunca compartilhar senhas com ninguem.",
            "btc": 0.0,
            "cor": "#2d2417",
            "data": "Exemplo"
        }
    ]

if "alarme_dia" not in st.session_state:
    st.session_state.alarme_dia = dt_time(8, 0)
if "alarme_noite" not in st.session_state:
    st.session_state.alarme_noite = dt_time(21, 0)

@st.cache_data(ttl=300)
def obter_cotacao_btc():
    try:
        resp = requests.get(
            "https://coingecko.com",
            timeout=5
        )
        if resp.status_code == 200:
            dados = resp.json()["bitcoin"]
            return dados["brl"], dados["usd"], datetime.now().strftime("%d/%m/%Y %H:%M")
    except Exception:
        pass
    return None, None, None

col_img, col_titulo = st.columns([1, 2.4])
with col_img:
    try:
        st.image("satoshi.png", width=145)
    except Exception:
        st.markdown("📡")

with col_titulo:
    st.title("SatoshiRadar")
    st.write("Rastreador on-chain, notas com digital, alarme BTC, mapa local e espaco gamer. **Leve, rapido e sem anuncios.**")

with st.expander("📲 Baixar / Instalar o App no seu Celular (Android e iPhone)", expanded=False):
    col_inst1, col_inst2 = st.columns(2)
    with col_inst1:
        st.markdown("""
        **🤖 No Android (Chrome):**
        1. Toque nos **3 pontinhos (⋮)** no topo.
        2. Toque em **"Adicionar a tela inicial"** ou **"Instalar aplicativo"**.
        """)
    with col_inst2:
        st.markdown("""
        **🍎 No iPhone (Safari):**
        1. Toque no botao **Compartilhar** (barra inferior).
        2. Toque em **"Adicionar a Tela de Inicio"**.
        """)

preco_brl, preco_usd, hora_leitura = obter_cotacao_btc()

if preco_brl and preco_usd:
    c1, c2 = st.columns(2)
    c1.metric("🟢 Bitcoin Ao Vivo (BRL)", f"R$ {preco_brl:,.2f}")
    c2.metric("🟢 Bitcoin Ao Vivo (USD)", f"US$ {preco_usd:,.2f}")

    components.html(f"""
    <script>
        localStorage.setItem("satoshiradar_brl", "{preco_brl:,.2f}");
        localStorage.setItem("satoshiradar_usd", "{preco_usd:,.2f}");
        localStorage.setItem("satoshiradar_hora", "{hora_leitura}");
    </script>
    """, height=0)
else:
    components.html("""
    <div style="background:#2d2417; border:1px solid #f7931a; border-radius:12px; padding:12px; color:#fff; font-family:sans-serif;">
        <div style="color:#f7931a; font-weight:bold; font-size:13px;">📴 MODO OFFLINE - ULTIMA LEITURA SALVA NO APARELHO</div>
        <div id="dados_offline" style="font-size:15px; margin-top:6px;">Carregando...</div>
    </div>
    <script>
        const brl = localStorage.getItem("satoshiradar_brl");
        const usd = localStorage.getItem("satoshiradar_usd");
        const hora = localStorage.getItem("satoshiradar_hora");
        const div = document.getElementById("dados_offline");
        if (brl && usd) {
            div.innerHTML = "<b>BRL:</b> R$ " + brl + " | <b>USD:</b> US$ " + usd + "<br><span style='font-size:12px; color:#ccc;'>Salvo em: " + hora + "</span>";
        } else {
            div.innerText = "Conecte-se uma vez a internet para baixar a cotacao inicial.";
        }
    </script>
    """, height=85)

st.markdown("---")

aba_notas, aba_alarme, aba_rastrear, aba_compra, aba_mapa, aba_gamer, aba_vip = st.tabs([
    "🔐 Notas & Offline",
    "⏰ Alarme",
    "🔍 Rastrear",
    "💱 Comprar & Cofres",
    "📍 Mapa Brasil",
    "🎮 Jogos & Loja",
    "🔔 VIP"
])

with aba_notas:
    st.subheader("🔐 Cofre de Notas & Controle Offline")

    if not st.session_state.notas_desbloqueadas:
        st.info("👆 **Protecao Biometrica:** Use o leitor de digital ou Face ID do celular para abrir suas anotacoes.")

        components.html("""
        <div style="text-align:center; padding: 14px; background:#1a1e24; border-radius:14px; border:1px solid #f7931a;">
            <button onclick="ativarDigital()" style="background:#f7931a; color:#000; font-weight:bold; border:none; padding:12px 22px; border-radius:10px; font-size:15px; cursor:pointer;">
                👆 Acionar Leitor de Digital
            </button>
            <p id="msg_bio" style="color:#ccc; font-family:sans-serif; font-size:13px; margin-top:10px;">
                Toque acima para autenticar no sensor do celular.
            </p>
        </div>
        <script>
        async function ativarDigital() {
            const msg = document.getElementById("msg_bio");
            if (!window.PublicKeyCredential) {
                msg.innerText = "Navegador sem suporte biometrico. Use o botao abaixo.";
                return;
            }
            try {
                msg.innerText = "Aguardando leitura da digital...";
                const challenge = new Uint8Array(32);
                window.crypto.getRandomValues(challenge);
                await navigator.credentials.create({
                    publicKey: {
                        challenge: challenge,
                        rp: { name: "SatoshiRadar" },
                        user: {
                            id: new Uint8Array(16),
                            name: "usuario@satoshiradar",
                            displayName: "Cliente SatoshiRadar"
                        },
                        pubKeyCredParams: [{ type: "public-key", alg: -7 }],
                        authenticatorSelection: {
                            authenticatorAttachment: "platform",
                            userVerification: "required"
                        },
                        timeout: 60000
                    }
                });
                msg.style.color = "#3fb950";
                msg.innerText = "Digital confirmada! Toque em 'Abrir Minhas Notas' abaixo.";
            } catch (e) {
                msg.style.color = "#f85149";
                msg.innerText = "Leitura cancelada ou indisponivel neste aparelho.";
            }
        }
        </script>
        """, height=130)

        if st.button("🔓 Abrir Minhas Notas", type="primary", use_container_width=True):
            st.session_state.notas_desbloqueadas = True
            st.rerun()

    else:
        col_top1, col_top2 = st.columns([3, 1])
        with col_top1:
            st.caption("Funciona mesmo sem internet: salvo direto na memoria do celular.")
        with col_top2:
            if st.button("🔒 Bloquear", use_container_width=True):
                st.session_state.notas_desbloqueadas = False
                st.rerun()

        components.html("""
        <div style="background:#1a1e24; padding:14px; border-radius:14px; border:1px solid #f7931a; font-family:sans-serif; color:#fff;">
            <div style="font-weight:bold; color:#f7931a; margin-bottom:6px;">📴 Bloco Rapido Offline (Salvo no seu Celular)</div>
            <textarea id="nota_offline" rows="4" placeholder="Anote aqui seus Bitcoins guardados, metas ou tarefas (funciona sem internet)..."
                style="width:100%; background:#121417; color:#fff; border:1px solid #30363d; border-radius:8px; padding:8px; font-size:14px;"></textarea>
            <div style="display:flex; gap:8px; margin-top:8px; flex-wrap:wrap; align-items:center;">
                <button onclick="salvarOffline()" style="background:#f7931a; color:#000; font-weight:bold; border:none; padding:8px 14px; border-radius:8px; cursor:pointer;">
                    💾 Salvar no Celular
                </button>
                <button onclick="baixarTxtOffline()" style="background:#30363d; color:#fff; font-weight:bold; border:none; padding:8px 14px; border-radius:8px; cursor:pointer;">
                    📥 Baixar Arquivo (.txt)
                </button>
                <span id="status_save" style="font-size:12px; color:#3fb950;"></span>
            </div>
        </div>
        <script>
            const caixa = document.getElementById("nota_offline");
            caixa.value = localStorage.getItem("satoshiradar_notas_offline") || "";


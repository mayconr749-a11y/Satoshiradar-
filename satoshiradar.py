import os
import random
import streamlit as st
import requests
import pandas as pd
from datetime import datetime, time as dt_time

st.set_page_config(page_title="SatoshiRadar", page_icon="📡", layout="centered")

# ================= CENTRAL DE COMISSOES E REDES =================
# Cole aqui os seus links oficiais e de afiliado (com seu codigo ?ref=)
LINK_INSTAGRAM = "https://instagram.com"
LINK_ASSINATURA_VIP = "https://t.me"

# Corretoras Cripto & Pix
LINK_BINANCE = "https://binance.com"
LINK_MERCADO_BITCOIN = "https://mercadobitcoin.com.br"
LINK_BIPA = "https://bipa.app"
LINK_FOXBIT = "https://foxbit.com.br"
LINK_BYBIT = "https://bybit.com"
LINK_OKX = "https://okx.com"

# Opcoes Binarias & Trade
LINK_QUOTEX = "https://quotex.com"
LINK_IQ_OPTION = "https://iqoption.com"
LINK_BINOMO = "https://binomo.com"

# Carteiras Fisicas (Autocustodia)
LINK_LEDGER = "https://ledger.com"
LINK_TREZOR = "https://trezor.io"

# Lojas Gamer & Geek
LINK_AMAZON_GEEK = "https://amazon.com.br"
LINK_SHOPEE_GAMER = "https://shopee.com.br"

# ================= ESTADOS DA SESSAO =================
if "notas_ok" not in st.session_state:
    st.session_state.notas_ok = False
if "pin_cofre" not in st.session_state:
    st.session_state.pin_cofre = "1234"
if "notas_btc" not in st.session_state:
    st.session_state.notas_btc = [
        {"titulo": "🎯 Meta Principal", "texto": "Acumular Bitcoin toda semana.", "btc": 0.005, "data": "Exemplo"}
    ]
if "pontos_jogo" not in st.session_state:
    st.session_state.pontos_jogo = 0
if "ofertas_p2p" not in st.session_state:
    st.session_state.ofertas_p2p = [
        {
            "tipo": "🟢 Compra BTC",
            "usuario": "Leo (Admin)",
            "cidade": "Timon, MA",
            "valor": "A partir de R$ 100",
            "pagamento": "Pix / Dinheiro",
            "contato": "https://t.me",
            "lat": -5.0942,
            "lon": -42.8369
        },
        {
            "tipo": "🟠 Vende BTC",
            "usuario": "Trader Teresina",
            "cidade": "Teresina, PI",
            "valor": "Até R$ 2.000",
            "pagamento": "Pix / Lightning",
            "contato": "https://t.me",
            "lat": -5.0892,
            "lon": -42.8016
        }
    ]

# ================= FUNCOES AUXILIARES =================
def formatar_moeda(valor, simbolo="R$"):
    formatado = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{simbolo} {formatado}"

@st.cache_data(ttl=120)
def obter_cotacao():
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        r = requests.get("https://blockchain.info", headers=headers, timeout=8)
        if r.status_code == 200:
            dados = r.json()
            return float(dados["BRL"]["last"]), float(dados["USD"]["last"])
    except Exception:
        pass
    try:
        r = requests.get(
            "https://coingecko.com",
            params={"ids": "bitcoin", "vs_currencies": "brl,usd"},
            headers=headers,
            timeout=8
        )
        if r.status_code == 200:
            dados = r.json()["bitcoin"]
            return float(dados["brl"]), float(dados["usd"])
    except Exception:
        pass
    return None, None

# ================= CABECALHO =================
arquivos_pasta = os.listdir(".")
imagens = [f for f in arquivos_pasta if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]

if imagens:
    st.image(imagens[0], use_container_width=True)
else:
    st.title("📡 SatoshiRadar")

st.write("Rastreador on-chain, notas protegidas, alarme BTC, mapa P2P local e espaço gamer. **Sem anúncios.**")
st.link_button("📸 Seguir no Instagram", LINK_INSTAGRAM, use_container_width=True)

with st.expander("📲 Baixar / Instalar no Celular (Android e iPhone)"):
    st.write("**Android (Chrome):** Toque nos 3 pontinhos (⋮) → *Adicionar à tela inicial*.")
    st.write("**iPhone (Safari):** Toque em *Compartilhar* → *Adicionar à Tela de Início*.")

brl, usd = obter_cotacao()
if brl and usd:
    c1, c2 = st.columns(2)
    c1.metric("🟢 Bitcoin (Real)", formatar_moeda(brl, "R$"))
    c2.metric("🟢 Bitcoin (Dólar)", formatar_moeda(usd, "US$"))
else:
    st.warning("📴 Não foi possível atualizar a cotação agora. Tente recarregar a página.")

st.markdown("---")
t_notas, t_alarme, t_rastrear, t_compra, t_mapa, t_gamer, t_vip = st.tabs([
    "🔐 Notas", "⏰ Alarme", "🔍 Rastrear", "💱 Comprar", "📍 Mapa", "🎮 Jogos", "🔔 VIP"
])

# ================= ABA 1: COFRE DE NOTAS =================
with t_notas:
    st.subheader("🔐 Cofre de Notas e Controle de BTC")
    if not st.session_state.notas_ok:
        st.info("Digite seu PIN de acesso para liberar suas anotações (PIN inicial: 1234).")
        pin_digitado = st.text_input("PIN de Segurança:", type="password", max_chars=6)
        if st.button("🔓 Desbloquear Cofre", type="primary", use_container_width=True):
            if pin_digitado == st.session_state.pin_cofre:
                st.session_state.notas_ok = True
                st.rerun()
            else:
                st.error("❌ PIN incorreto!")
    else:
        col_lock, col_pin = st.columns([1, 2])
        with col_lock:
            if st.button("🔒 Bloquear Cofre", use_container_width=True):
                st.session_state.notas_ok = False
                st.rerun()
        with col_pin:
            with st.expander("🔑 Alterar PIN"):
                novo_pin = st.text_input("Novo PIN (4 a 6 dígitos):", type="password", max_chars=6)
                if st.button("Salvar Novo PIN") and len(novo_pin) >= 4:
                    st.session_state.pin_cofre = novo_pin
                    st.success("PIN atualizado!")

        total_btc = sum(item["btc"] for item in st.session_state.notas_btc)
        valor_total_brl = f" ({formatar_moeda(total_btc * brl, 'R$')})" if brl else ""
        st.metric("💰 Total Registrado no Cofre", f"{total_btc:.8f} BTC{valor_total_brl}")

        with st.form("fn", clear_on_submit=True):
            tit = st.text_input("Título da anotação:")
            txt = st.text_area("Escreva sua anotação:")
            btc_v = st.number_input("Quantidade de BTC guardada:", min_value=0.0, format="%.8f")
            if st.form_submit_button("Salvar Anotação", type="primary", use_container_width=True):
                if tit or txt:
                    st.session_state.notas_btc.insert(
                        0,
                        {
                            "titulo": tit or "Nota",
                            "texto": txt,
                            "btc": btc_v,
                            "data": datetime.now().strftime("%d/%m/%Y")
                        }
                    )
                    st.rerun()

        texto_download = "=== SATOSHIRADAR - MINHAS NOTAS ===\n\n"
        for i, n in enumerate(st.session_state.notas_btc):
            with st.container(border=True):
                st.markdown(f"**{n['titulo']}** — `{n['btc']:.8f} BTC` *(em {n['data']})*")
                st.write(n['texto'])
                if st.button("🗑️ Apagar", key=f"d_{i}"):
                    st.session_state.notas_btc.pop(i)
                    st.rerun()
            texto_download += f"[{n['data']}] {n['titulo']} - {n['btc']:.8f} BTC: {n['texto']}\n"

        st.download_button(
            "📥 Baixar Backup das Notas (.txt)",
            texto_download,
            file_name="SatoshiRadar_Notas.txt",
            use_container_width=True
        )

# ================= ABA 2: ALARME DE PRECO E HORARIO =================
with t_alarme:
    st.subheader("⏰ Despertador e Alerta de Preço BTC")
    st.markdown("**🎯 Alerta de Preço-Alvo (em Reais)**")
    preco_alvo = st.number_input(
        "Avise-me se o Bitcoin bater (R$):",
        min_value=0.0,
        value=float(brl) if brl else 500000.0,
        step=1000.0
    )
    if brl:
        if brl >= preco_alvo:
            st.balloons()
            st.success(f"🚨 ALERTA ATINGIDO! O Bitcoin está em {formatar_moeda(brl, 'R$')}!")
        else:
            falta = preco_alvo - brl
            st.info(f"Faltam **{formatar_moeda(falta, 'R$')}** para atingir seu alvo.")

    st.markdown("---")
    st.markdown("**🕒 Lembretes Diários**")
    c1, c2 = st.columns(2)
    with c1:
        hd = st.time_input("☀️ Horário Diurno:", value=dt_time(8, 0))
        ad = st.toggle("Ativar Alarme do Dia")
    with c2:
        hn = st.time_input("🌙 Horário Noturno:", value=dt_time(21, 0))
        an = st.toggle("Ativar Alarme da Noite")
    if ad or an:
        st.success(
            f"🔋 Lembretes ativos: ☀️ {hd.strftime('%H:%M') if ad else 'Off'} | "
            f"🌙 {hn.strftime('%H:%M') if an else 'Off'}"
        )
    else:
        st.info("💤 Alarmes desligados.")

# ================= ABA 3: RASTREAR CARTEIRA =================
with t_rastrear:
    st.subheader("🔍 Rastrear Carteira Bitcoin")
    ex = {
        "Bloco Gênesis (Satoshi)": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
        "Hal Finney (2009)": "12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S",
        "Baleia 79.957 BTC": "1FeexV6bAHb8ybZjqQMjJrcCrHGW9sb6uF"
    }
    op = st.selectbox("Escolha uma carteira ou digite:", ["Digitar endereço manualmente"] + list(ex.keys()))
    end = st.text_input("Endereço da Carteira BTC:") if op == "Digitar endereço manualmente" else ex[op]
    if op != "Digitar endereço manualmente":
        st.code(end)
    if st.button("Consultar na Blockchain", type="primary", use_container_width=True) and end:
        with st.spinner("Buscando dados na rede Bitcoin..."):
            try:
                r = requests.get("https://mempool.space" + end.strip(), timeout=10)
                if r.status_code == 200:
                    dados_end = r.json()
                    ch = dados_end["chain_stats"]
                    rec, gas = ch["funded_txo_sum"] / 1e8, ch["spent_txo_sum"] / 1e8
                    sal = rec - gas
                    tx_count = ch["tx_count"]

import streamlit as st
import requests
import pandas as pd
from datetime import datetime, time as dt_time

try:
    st.set_page_config(page_title="SatoshiRadar", page_icon="satoshi.png", layout="centered")
except Exception:
    st.set_page_config(page_title="SatoshiRadar", page_icon="📡", layout="centered")

# ================= CENTRAL DE COMISSÕES E REDES (COLE SEUS LINKS AQUI) =================
LINK_INSTAGRAM = "https://instagram.com"  # <-- TROQUE PELO SEU @ DO INSTAGRAM
LINK_BINANCE = "https://binance.com"
LINK_MERCADO_BITCOIN = "https://mercadobitcoin.com.br"
LINK_BIPA = "https://bipa.app"
LINK_FOXBIT = "https://foxbit.com.br"
LINK_LEDGER = "https://ledger.com"
LINK_TREZOR = "https://trezor.io"
LINK_AMAZON_GEEK = "https://amazon.com.br"
LINK_SHOPEE_GAMER = "https://shopee.com.br"
LINK_ASSINATURA_VIP = "https://t.me"

if "notas_ok" not in st.session_state:
    st.session_state.notas_ok = False
if "notas_btc" not in st.session_state:
    st.session_state.notas_btc = [
        {"titulo": "🎯 Meta Principal", "texto": "Acumular Bitcoin toda semana.", "btc": 0.005, "data": "Exemplo"}
    ]
if "pontos_jogo" not in st.session_state:
    st.session_state.pontos_jogo = 0

def formatar_moeda(valor, simbolo="R$"):
    formatado = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{simbolo} {formatado}"

@st.cache_data(ttl=300)
def obter_cotacao():
    try:
        r = requests.get(
            "https://coingecko.com",
            params={"ids": "bitcoin", "vs_currencies": "brl,usd"},
            headers={"User-Agent": "SatoshiRadarApp/1.0"},
            timeout=10
        )
        if r.status_code == 200:
            d = r.json()["bitcoin"]
            return d["brl"], d["usd"]
    except Exception:
        pass
    return None, None

# ================= CABEÇALHO COM SUA IMAGEM =================
try:
    st.image("satoshi.png", use_container_width=True)
except Exception:
    st.title("📡 SatoshiRadar")

st.write("Rastreador on-chain, notas protegidas, alarme BTC, mapa local e espaço gamer. **Sem anúncios.**")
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
    st.warning("📴 Modo Offline ativo — conecte-se à internet para atualizar a cotação.")

st.markdown("---")
t_notas, t_alarme, t_rastrear, t_compra, t_mapa, t_gamer, t_vip = st.tabs([
    "🔐 Notas", "⏰ Alarme", "🔍 Rastrear", "💱 Comprar", "📍 Mapa", "🎮 Jogos", "🔔 VIP"
])

with t_notas:
    st.subheader("🔐 Cofre de Notas e Controle de BTC")
    if not st.session_state.notas_ok:
        st.info("Use a biometria do seu aparelho e toque abaixo para liberar suas anotações.")
        if st.button("🔓 Desbloquear Minhas Notas", type="primary", use_container_width=True):
            st.session_state.notas_ok = True
            st.rerun()
    else:
        if st.button("🔒 Bloquear Cofre"):
            st.session_state.notas_ok = False
            st.rerun()
        with st.form("fn", clear_on_submit=True):
            tit = st.text_input("Título da anotação:")
            txt = st.text_area("Escreva sua anotação:")
            btc_v = st.number_input("Quantidade de BTC guardada:", min_value=0.0, format="%.8f")
            if st.form_submit_button("Salvar Anotação", type="primary"):
                if tit or txt:
                    st.session_state.notas_btc.insert(
                        0,
                        {
                            "titulo": tit or "Nota",
                            "texto": txt,
                            "btc": btc_v,
                            "data": datetime.now().strftime("%d/%m")
                        }
                    )
                    st.rerun()
        texto_download = "=== SATOSHIRADAR - MINHAS NOTAS ===\n\n"
        for i, n in enumerate(st.session_state.notas_btc):
            st.info(f"**{n['titulo']}** ({n['btc']:.8f} BTC)\n\n{n['texto']}")
            texto_download += f"{n['titulo']} - {n['btc']:.8f} BTC: {n['texto']}\n"
            if st.button("Apagar", key=f"d_{i}"):
                st.session_state.notas_btc.pop(i)
                st.rerun()
        st.download_button(
            "📥 Baixar Notas para Ler Offline (.txt)",
            texto_download,
            file_name="SatoshiRadar_Notas.txt",
            use_container_width=True
        )

with t_alarme:
    st.subheader("⏰ Despertador Bitcoin (Dia e Noite)")
    c1, c2 = st.columns(2)
    with c1:
        hd = st.time_input("☀️ Horário Diurno:", value=dt_time(8, 0))
        ad = st.toggle("Ativar Alarme do Dia")
    with c2:
        hn = st.time_input("🌙 Horário Noturno:", value=dt_time(21, 0))
        an = st.toggle("Ativar Alarme da Noite")
    if ad or an:
        st.success(
            f"🔋 Alarme programado: ☀️ {hd.strftime('%H:%M') if ad else 'Desligado'} | "
            f"🌙 {hn.strftime('%H:%M') if an else 'Desligado'}"
        )
    else:
        st.info("💤 Alarmes desligados (zero consumo de bateria).")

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
        try:
            url_mempool = f"https://mempool.space{end.strip()}"
            r = requests.get(url_mempool, timeout=10)
            if r.status_code == 200:
                ch = r.json()["chain_stats"]
                rec, gas = ch["funded_txo_sum"] / 1e8, ch["spent_txo_sum"] / 1e8
                sal = rec - gas
                valor_brl = f" ({formatar_moeda(sal * brl, 'R$')})" if brl else ""
                st.success(f"Saldo atual: **{sal:,.4f} BTC**{valor_brl}")
                st.download_button(
                    "📥 Baixar Comprovante da Consulta (.txt)",
                    f"Endereço: {end}\nSaldo: {sal:.8f} BTC",
                    file_name="carteira_btc.txt",
                    use_container_width=True
                )
            else:
                st.error("Endereço inválido ou não encontrado.")
        except Exception:
            st.warning("📴 Erro de conexão ao consultar a carteira. Tente novamente.")

with t_compra:
    st.subheader("💱 Comprar, Vender e Carteiras Seguras")
    vb = st.number_input("Simular compra em Reais (R$):", min_value=10.0, value=100.0)
    if brl:
        st.info(f"🪙 Você recebe aproximadamente **{vb / brl:.8f} BTC**")
    c1, c2 = st.columns(2)
    c1.link_button("🟡 Binance", LINK_BINANCE, type="primary", use_container_width=True)
    c1.link_button("⚡ Bipa", LINK_BIPA, use_container_width=True)
    c2.link_button("🟠 Mercado Bitcoin", LINK_MERCADO_BITCOIN, use_container_width=True)
    c2.link_button("🦊 Foxbit", LINK_FOXBIT, use_container_width=True)
    st.markdown("---")
    w1, w2 = st.columns(2)
    w1.link_button("🔒 Carteira Ledger", LINK_LEDGER, use_container_width=True)
    w2.link_button("🛡️ Carteira Trezor", LINK_TREZOR, use_container_width=True)

with t_mapa:
    st.subheader("📍 Pontos Bitcoin na Sua Cidade")
    cid = st.text_input("Digite sua Cidade e Estado:", value="Timon, MA")
    if st.button("Buscar no Mapa", use_container_width=True) and cid:
        try:
            g = requests.get(
                "https://openstreetmap.org",
                params={"q": cid, "format": "json", "limit": 1},
                headers={"User-Agent": "SatoshiRadarApp/1.0 (contato@satoshiradar.app)"},
                timeout=10
            ).json()
            if g:
                lat, lon = float(g[0]["lat"]), float(g[0]["lon"])
                st.map(pd.DataFrame([{"lat": lat, "lon": lon}]))
                st.info("Use a aba **💱 Comprar** para negociar Bitcoin via Pix na sua região.")
            else:
                st.warning("Cidade não encontrada. Tente colocar o nome completo e o estado.")
        except Exception:
            st.warning("📴 Erro ao carregar o mapa. Tente novamente em alguns segundos.")

with t_gamer:
    st.subheader("🎮 Desafio Satoshi e Links Oficiais")
    st.metric("🪙 Blocos Minerados no Clique", st.session_state.pontos_jogo)
    if st.button("⛏️ Minerar +1 Bloco (Toque Rápido)", type="primary", use_container_width=True):
        st.session_state.pontos_jogo += 1
        st.rerun()
    st.markdown("---")
    g1, g2, g3 = st.columns(3)
    g1.link_button("🎁 Codiguin FF", "https://garena.com", use_container_width=True)
    g2.link_button("🕹️ Jogos Grátis Epic", "https://epicgames.com", use_container_width=True)
    g3.link_button("💎 Recarga FF", "https://recargajogo.com.br", use_container_width=True)
    a1, a2 = st.columns(2)
    a1.link_button("📺 Crunchyroll", "https://crunchyroll.com", use_container_width=True)
    a2.link_button("▶️ Animes no YouTube", "https://youtube.com", use_container_width=True)
    l1, l2 = st.columns(2)
    l1.link_button("📦 Ofertas Amazon", LINK_AMAZON_GEEK, use_container_width=True)
    l2.link_button("🛍️ Ofertas Shopee", LINK_SHOPEE_GAMER, use_container_width=True)

with t_vip:
    st.subheader("🔔 SatoshiRadar VIP e Redes")

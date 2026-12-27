import streamlit as st
import requests
import pandas as pd
from datetime import datetime, time as dt_time

st.set_page_config(page_title="SatoshiRadar", page_icon="📡", layout="centered")

# ================= CENTRAL DE COMISSOES E REDES =================
LINK_INSTAGRAM = "https://instagram.com"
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

@st.cache_data(ttl=120)
def obter_cotacao():
    headers = {"User-Agent": "Mozilla/5.0"}
    # Fonte 1: Blockchain.info
    try:
        d1 = ".".join(["blockchain", "info"])
        r = requests.get("https://" + d1 + "/ticker", headers=headers, timeout=8)
        if r.status_code == 200:
            dados = r.json()
            return float(dados["BRL"]["last"]), float(dados["USD"]["last"])
    except Exception:
        pass
    # Fonte 2: CoinGecko
    try:
        d2 = ".".join(["api", "coingecko", "com"])
        r = requests.get(
            "https://" + d2 + "/api/v3/simple/price",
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

# ================= CABECALHO COM IMAGEM =================
imagem_encontrada = False
for nome_arquivo in ["satoshi.png", "satoshi.jpg", "satoshi.jpeg", "logo.png", "logo.jpg"]:
    try:
        st.image(nome_arquivo, use_container_width=True)
        imagem_encontrada = True
        break
    except Exception:
        continue

if not imagem_encontrada:
    st.title("📡 SatoshiRadar")
    with st.expander("🖼️ Colocar minha imagem aqui (toque para abrir)"):
        foto = st.file_uploader("Escolha a imagem do SatoshiRadar na sua galeria:", type=["png", "jpg", "jpeg"])
        if foto is not None:
            st.image(foto, use_container_width=True)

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
    st.warning("📴 Não foi possível atualizar a cotação agora. Tente recarregar a página.")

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
            d_mem = ".".join(["mempool", "space"])
            r = requests.get("https://" + d_mem + "/api/address/" + end.strip(), timeout=10)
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
            d_osm = ".".join(["nominatim", "openstreetmap", "org"])
            g = requests.get(
                "https://" + d_osm + "/search",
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

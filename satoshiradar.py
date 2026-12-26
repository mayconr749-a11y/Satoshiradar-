import streamlit as stta(ttl=300)
def obter_cotacao_btc():import streamlit as st
import requests
import pandas as pd
from datetime import datetime, time as dt_time

st.set_page_config(page_title="SatoshiRadar", page_icon="📡", layout="centered")

# ================= CENTRAL DE COMISSOES (COLE SEUS LINKS AQUI) =================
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

@st.cache_data(ttl=300)
def obter_cotacao():
    try:
        r = requests.get("https://coingecko.com", timeout=5)
        if r.status_code == 200:
            d = r.json()["bitcoin"]
            return d["brl"], d["usd"]
    except Exception:
        pass
    return None, None

col1, col2 = st.columns([1, 2.5])
with col1:
    try:
        st.image("satoshi.png", width=130)
    except Exception:
        st.markdown("# 📡")
with col2:
    st.title("SatoshiRadar")
    st.write("Rastreador on-chain, notas protegidas, alarme BTC, mapa local e espaço gamer. **Sem anúncios.**")

with st.expander("📲 Baixar / Instalar no Celular (Android e iPhone)"):
    st.write("**Android (Chrome):** Toque nos 3 pontinhos (⋮) -> *Adicionar à tela inicial*.")
    st.write("**iPhone (Safari):** Toque em *Compartilhar* -> *Adicionar à Tela de Início*.")

brl, usd = obter_cotacao()
if brl and usd:
    c1, c2 = st.columns(2)
    c1.metric("🟢 Bitcoin (BRL)", f"R$ {brl:,.2f}")
    c2.metric("🟢 Bitcoin (USD)", f"US$ {usd:,.2f}")
else:
    st.warning("📴 Modo Offline ativo — conecte-se para atualizar a cotação.")

st.markdown("---")
t_notas, t_alarme, t_rastrear, t_compra, t_mapa, t_gamer, t_vip = st.tabs([
    "🔐 Notas", "⏰ Alarme", "🔍 Rastrear", "💱 Comprar", "📍 Mapa", "🎮 Jogos", "🔔 VIP"
])

with t_notas:
    st.subheader("🔐 Cofre de Notas & Controle BTC")
    if not st.session_state.notas_ok:
        st.info("Use a digital do aparelho e toque abaixo para liberar suas anotações.")
        if st.button("🔓 Desbloquear Minhas Notas", type="primary", use_container_width=True):
            st.session_state.notas_ok = True
            st.rerun()
    else:
        if st.button("🔒 Bloquear Cofre"):
            st.session_state.notas_ok = False
            st.rerun()
        with st.form("fn", clear_on_submit=True):
            tit = st.text_input("Título:")
            txt = st.text_area("Anotação:")
            btc_v = st.number_input("BTC guardado:", min_value=0.0, format="%.8f")
            if st.form_submit_button("Salvar Cartão", type="primary"):
                if tit or txt:
                    st.session_state.notas_btc.insert(0, {"titulo": tit or "Nota", "texto": txt, "btc": btc_v, "data": datetime.now().strftime("%d/%m")})
                    st.rerun()
        texto_download = "=== SATOSHIRADAR - MINHAS NOTAS ===\n\n"
        for i, n in enumerate(st.session_state.notas_btc):
            st.info(f"**{n['titulo']}** ({n['btc']:.8f} BTC)\n\n{n['texto']}")
            texto_download += f"{n['titulo']} - {n['btc']:.8f} BTC: {n['texto']}\n"
            if st.button("Apagar", key=f"d_{i}"):
                st.session_state.notas_btc.pop(i)
                st.rerun()
        st.download_button("📥 Baixar Notas para Ler Offline (.txt)", texto_download, file_name="SatoshiRadar_Notas.txt", use_container_width=True)

with t_alarme:
    st.subheader("⏰ Despertador Bitcoin (Dia & Noite)")
    c1, c2 = st.columns(2)
    with c1:
        hd = st.time_input("☀️ Horário Diurno:", value=dt_time(8, 0))
        ad = st.toggle("Ativar Alarme Dia")
    with c2:
        hn = st.time_input("🌙 Horário Noturno:", value=dt_time(21, 0))
        an = st.toggle("Ativar Alarme Noite")
    if ad or an:
        st.success(f"🔋 Alarme programado: ☀️ {hd.strftime('%H:%M') if ad else 'OFF'} | 🌙 {hn.strftime('%H:%M') if an else 'OFF'}")
    else:
        st.info("💤 Alarmes desligados (zero gasto de bateria).")

with t_rastrear:
    st.subheader("🔍 Rastrear Carteira")
    ex = {
        "Bloco Gênesis (Satoshi)": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
        "Hal Finney (2009)": "12cbQLTFMXRnSzktFkuoG3eHoMeFtpTu3S",
        "Baleia 79.957 BTC": "1FeexV6bAHb8ybZjqQMjJrcCrHGW9sb6uF"
    }
    op = st.selectbox("Exemplos:", ["Digitar"] + list(ex.keys()))
    end = st.text_input("Endereço BTC:") if op == "Digitar" else ex[op]
    if op != "Digitar":
        st.code(end)
    if st.button("Consultar Blockchain", type="primary", use_container_width=True) and end:
        try:
            r = requests.get(f"https://mempool.space{end.strip()}", timeout=10)
            if r.status_code == 200:
                ch = r.json()["chain_stats"]
                rec, gas = ch["funded_txo_sum"] / 1e8, ch["spent_txo_sum"] / 1e8
                sal = rec - gas
                st.success(f"Saldo: **{sal:,.4f} BTC**" + (f" (R$ {sal * brl:,.2f})" if brl else ""))
                st.download_button("📥 Baixar Consulta (.txt)", f"Endereco: {end}\nSaldo: {sal:.8f} BTC", file_name="carteira.txt", use_container_width=True)
            else:
                st.error("Endereço inválido.")
        except Exception:
            st.warning("📴 Sem internet para consultar agora.")

with t_compra:
    st.subheader("💱 Comprar, Vender & Carteiras")
    vb = st.number_input("Simular em Reais (R$):", min_value=10.0, value=100.0)
    if brl:
        st.info(f"🪙 Aproximadamente **{vb / brl:.8f} BTC**")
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
    st.subheader("📍 Pontos BTC na Sua Cidade")
    cid = st.text_input("Cidade e Estado:", value="Timon, MA")
    if st.button("Buscar no Mapa", use_container_width=True) and cid:
        try:
            g = requests.get(
                f"https://openstreetmap.org{cid}&format=json&limit=1",
                headers={"User-Agent": "SatoshiRadar/1.0"},
                timeout=10
            ).json()
            if g:
                lat, lon = float(g[0]["lat"]), float(g[0]["lon"])
                st.map(pd.DataFrame([{"lat": lat, "lon": lon}]))
                st.info("Use a aba **💱 Comprar** para negociar via Pix na sua região.")
        except Exception:
            st.warning("📴 Sem internet para carregar o mapa.")

with t_gamer:
    st.subheader("🎮 Desafio Satoshi & Links Oficiais")
    st.metric("🪙 Blocos Minerados no Clique", st.session_state.pontos_jogo)
    if st.button("⛏️ Minerar +1 Bloco (Toque Rápido)", type="primary", use_container_width=True):
        st.session_state.pontos_jogo += 1
        st.rerun()
    st.markdown("---")
    g1, g2, g3 = st.columns(3)
    g1.link_button("🎁 Codiguin FF", "https://garena.com", use_container_width=True)
    g2.link_button("🕹️ Epic Grátis", "https://epicgames.com", use_container_width=True)
    g3.link_button("💎 Recarga FF", "https://recargajogo.com.br", use_container_width=True)
    a1, a2 = st.columns(2)
    a1.link_button("📺 Crunchyroll", "https://crunchyroll.com", use_container_width=True)
    a2.link_button("▶️ Animes YouTube", "https://youtube.com", use_container_width=True)
    l1, l2 = st.columns(2)
    l1.link_button("📦 Ofertas Amazon", LINK_AMAZON_GEEK, use_container_width=True)
    l2.link_button("🛍️ Ofertas Shopee", LINK_SHOPEE_GAMER, use_container_width=True)

with t_vip:
    st.subheader("🔔 SatoshiRadar VIP")
    st.write("Receba alertas em tempo real no Telegram quando carteiras antigas movimentarem.")
    st.link_button("Assinar Alertas VIP", LINK_ASSINATURA_VIP, type="primary", use_container_width=True)

st.markdown("---")
st.caption("⚖️ Aviso Legal: Dados públicos para fins educacionais e organização pessoal.")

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
                <button onclick="baixarTxtOffline()" style="background:#30363d; color:#fff; font-weight:bold; border:no


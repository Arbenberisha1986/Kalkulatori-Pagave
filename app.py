import streamlit as st

st.set_page_config(page_title="Kalkulatori i Pagës", layout="centered")

# CSS për dizajn të pastër
st.markdown("""
    <style>
    .card { background-color: #f8f9fa; padding: 20px; border-radius: 15px; border: 1px solid #e1e4e8; margin-bottom: 20px; }
    .big-text { font-size: 24px; font-weight: bold; color: #007BFF; }
    </style>
    """, unsafe_allow_html=True)

def llogarit_tatimin(baza_tatimore):
    # Logjika e tatimit në Kosovë
    tatimi = 0
    if baza_tatimore > 80:
        if baza_tatimore <= 250: tatimi = (baza_tatimore - 80) * 0.04
        elif baza_tatimore <= 450: tatimi = 6.8 + (baza_tatimore - 250) * 0.08
        else: tatimi = 22.8 + (baza_tatimore - 450) * 0.10
    return tatimi

def bruto_ne_neto(bruto):
    kontributi = bruto * 0.05
    baza_tatimore = bruto - kontributi
    tatimi = llogarit_tatimin(baza_tatimore)
    return bruto - kontributi - tatimi

st.title("💼 Kalkulatori i Pagave - Kosovë")

# Seksioni 1: Neto në Bruto
st.subheader("⬇️ Llogarit Bruto nga Neto")
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    n_in = st.number_input("Shkruani Pagen Neto (€):", min_value=0.0, step=10.0, key="neto_in")
    if st.button("Llogarit Bruto"):
        # Gjetja e brutos përmes përafrimit
        bruto = n_in * 1.15 # Përafrim fillestar
        for _ in range(5):
            bruto = n_in + (bruto * 0.05) + llogarit_tatimin(bruto - (bruto * 0.05))
        st.markdown(f'Paga Bruto e nevojshme: <span class="big-text">{bruto:,.2f} €</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.divider()

# Seksioni 2: Bruto në Neto
st.subheader("⬆️ Llogarit Neto nga Bruto")
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    b_in = st.number_input("Shkruani Pagen Bruto (€):", min_value=0.0, step=10.0, key="bruto_in")
    if st.button("Llogarit Neto"):
        neto = bruto_ne_neto(b_in)
        st.markdown(f'Paga Neto që do të merrni: <span class="big-text">{neto:,.2f} €</span>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

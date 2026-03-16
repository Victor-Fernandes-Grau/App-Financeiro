import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="App de Finanças",
    layout="wide"
)

# Título principal do aplicativo
st.title("Meu App de Finanças")

# Barra lateral
st.sidebar.title("Navegação")
page = st.sidebar.radio("Ir para", ["Dashboard", "Lançamentos", "Cartões", "Investimentos"])

# Conteúdo principal baseado na seleção da barra lateral
if page == "Dashboard":
    st.header("Dashboard Principal")
    st.write("Aqui você verá um resumo geral das suas finanças.")
elif page == "Lançamentos":
    st.header("Lançamentos")
    st.write("Registre e visualize seus lançamentos financeiros aqui.")
elif page == "Cartões":
    st.header("Cartões")
    st.write("Gerencie seus cartões de crédito e débito.")
elif page == "Investimentos":
    st.header("Investimentos")
    st.write("Acompanhe e gerencie seus investimentos.")

# Rodapé (opcional)
st.sidebar.markdown("---")
st.sidebar.write("App de Finanças v1.0")
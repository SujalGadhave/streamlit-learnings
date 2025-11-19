import streamlit as st

st.title("Hello App")
st.subheader("Brewed with Streamlit")
st.text("Welcome to your first interactive app")
st.write("Choose your fav. variety of chai")

chai = st.selectbox("Your fav chai: ", ["Masala chai","Lemon tea","Adrak chai","Kesar chai"])

st.write(f"You chose {chai}. Excellent choice...")

st.success("Your chai has been brewed.")
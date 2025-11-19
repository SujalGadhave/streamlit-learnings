import streamlit as st 

st.title("Chai taste poll")

col1, col2 = st.columns(2)

with col1:
    st.header("Masala chai")
    st.image("https://masalaandchai.com/wp-content/uploads/2021/07/Masala-Chai.jpg")
    vote1 = st.button("Vote for Masala chai", width=200)
    
with col2:
    st.header("Adrak chai")
    st.image("https://i.pinimg.com/736x/3a/9f/c4/3a9fc4cb640e719562aa205c38c9a883.jpg", width=200)
    vote2 = st.button("Vote for adrak chai")
    
if vote1:
    st.success("Thanks for voting masala chai")
elif vote2:
    st.success("Thanks for voting adrak chai")

name = st.sidebar.text_input("Enter Your Name")
tea = st.sidebar.selectbox("Choose your chai", ["Masala", "Kesar", "Adrak"])

st.write(f"Welcome {name} and your {tea} chai is getting ready")

with st.expander("Show chai making instructions"):
    st.write("""
             1. Boil water with tea leaves
             2. Add milk and spices 
             3. Serve hot
             """)

st.markdown('# Welcome to Chai app')
st.markdown('> Blockquote')
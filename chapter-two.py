import streamlit as st 

st.title("Chai Maker App")

if st.button("Make chai"):
    st.success("Your chai is being brewed")
    
add_Masala = st.checkbox("Add Masala")

if add_Masala:
    st.success("Masala Added to your chai")

tea_type = st.radio("Pick your chai base: ", ["Milk","Water","Almond milk"])
st.write(f"Selected base {tea_type}")

flavour_type = st.selectbox("Select your favourite flavour: ", ["Kesar", "Adrak", "Elaichi", "Tulsi"])
st.write(f"Selected flavour {flavour_type}")

sugar_level = st.slider("Sugar level: ",0,5,2)

cup = st.number_input("How many cups: ", min_value=1, max_value=10, step=1)
st.write(f"Selected cups {cup}")

name = st.text_input("Enter your name")
if name:
    st.write(f"Welcome, {name} ! Your chai is on the way")
    
dob = st.date_input("Enter Your Birth date")
st.write(f"Your Birthdate is {dob}") 
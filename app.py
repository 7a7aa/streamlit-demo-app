import streamlit as st

st.title("Streamlit Demo App")

# Text Input
name = st.text_input("What's your name?")

if name:
    st.write(f"Hello, {name}!")

# Number Input
age = st.number_input("Enter your age", min_value=1, max_value=100)

st.write(f"Your age is: {age}")

# Button
if st.button("Click Me"):
    st.success("Button clicked successfully!")

# Slider
number = st.slider("Choose a number", 0, 100, 50)

st.write(f"You selected: {number}")

# Checkbox
if st.checkbox("Show Message"):
    st.write("Checkbox is checked!")


uploaded_file = st.file_uploader("Upload a file")

if uploaded_file is not None:
    st.write("File uploaded successfully!")
    st.write("File name:", uploaded_file.name)


st.subheader("Contact Form")

with st.form("contact_form"):
    user_name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    
    submitted = st.form_submit_button("Submit")
    
    if submitted:
        st.success("Thank you for your message!")
        st.write(f"We will contact {user_name} at {email}")
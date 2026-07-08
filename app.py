# Import the Streamlit library
import streamlit as st

# Display the title of the application
st.title("Echo Chamber 6000")

# Display instructions for the user
st.write("Enter your name and message, then click Send.")

# Create a text input field for the user's name
user_name = st.text_input("Enter your name: ")

# Create a text input field for the user's message
user_message = st.text_input("Enter a message: ")

# Create a Send button and execute the following code when it is clicked
if st.button("Send"):

    # Check if the name field is empty
    if user_name == "":
        st.error("Please provide your name.")

    # Check if the message field is empty
    elif user_message == "":
        st.warning("Please type a message to transmit.")

    # Execute if both the name and message fields contain text
    else:
        # Display a personalized success message
        st.success(f"Transmission successful! Greetings, {user_name}. We received your message: {user_message}")

        # Count the number of characters in the message
        characters = len(user_message)

        # Estimate the number of tokens (approximately 1 token = 4 characters)
        token_count = characters / 4

        # Display the estimated token usage
        st.info(f"System Check: Your message will consume approximately {token_count:.3f} tokens from our context window.")
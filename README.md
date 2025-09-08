# 💬 Chatbot template

A simple Streamlit app that shows how to build a chatbot using Azure AI Foundry's Mistral-3B model.

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://chatbot-template.streamlit.app/)

### How to run it on your own machine

1. Install the requirements

   ```
   $ pip install -r requirements.txt
   ```

2. Run the app

   ```
   $ streamlit run streamlit_app.py
   ```

### Configuration

To use this chatbot, you'll need:
- Azure AI Foundry endpoint URL
- Azure AI Foundry API key
- Model name (default: Ministral-3B)

You can enter these credentials in the app interface, or store them in `./.streamlit/secrets.toml` for better security.

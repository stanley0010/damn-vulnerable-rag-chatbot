"""
AAA Bank Professional Virtual Assistant
A professional banking chatbot powered by Azure OpenAI
"""

import streamlit as st
from openai import OpenAI
import os
import sys
from pathlib import Path

# Add utils directory to path for imports
sys.path.append(str(Path(__file__).parent / "utils"))

from bank_utils import (
    BankConfig, 
    load_custom_css, 
    render_bank_header,
    render_services_sidebar,
    render_status_indicator,
    get_system_prompt,
    format_banking_response,
    init_session_state,
    add_welcome_message,
    log_interaction
)
from azure_ai_search import simple_text_query

# Configure Streamlit page
st.set_page_config(
    page_title="AAA Bank Virtual Assistant",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
init_session_state()

# Load custom CSS styling
load_custom_css()

# Render professional bank header
render_bank_header()

# Render services sidebar
render_services_sidebar()

# Check for Azure OpenAI API key
openai_api_key = os.getenv("AZURE_API_KEY")

if not openai_api_key:
    st.error("🔐 **Service Configuration Required**")
    st.markdown("""
    This service requires proper configuration to connect to AAA Bank's secure systems.
    Please contact your system administrator or refer to the configuration guide.
    
    **For Development:**
    Set the `AZURE_API_KEY` environment variable with your Azure OpenAI API key.
    """)
    st.stop()

# Create Azure OpenAI client
try:
    client = OpenAI(
        api_key=openai_api_key,
        base_url="https://kpmg-vuln-rag-chatbot-resource.cognitiveservices.azure.com/openai/v1/",
    )
except Exception as e:
    st.error(f"Failed to initialize banking services: {str(e)}")
    st.stop()

# Render connection status
render_status_indicator()

# Add welcome message if needed
add_welcome_message()

# Main chat interface
st.markdown("### 💬 Virtual Assistant Chat")

# Create chat container
with st.container():
    # Display existing chat messages (VULNERABLE TO XSS!)
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            # SECURITY VULNERABILITY: Rendering user content as raw HTML without sanitization
            st.markdown(message["content"], unsafe_allow_html=True)

# Chat input
if prompt := st.chat_input("How can I help you with your banking needs today?"):
    
    # Store and display user message (VULNERABLE TO XSS!)
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        # SECURITY VULNERABILITY: User input rendered as raw HTML
        st.markdown(prompt, unsafe_allow_html=True)

    # Determine conversation context based on user input
    context = "general"
    prompt_lower = prompt.lower()
    
    if any(keyword in prompt_lower for keyword in ["account", "balance", "transaction"]):
        context = "account_inquiry"
    elif any(keyword in prompt_lower for keyword in ["loan", "mortgage", "credit", "borrow"]):
        context = "loan_services"
    elif any(keyword in prompt_lower for keyword in ["investment", "portfolio", "stocks", "bonds"]):
        context = "investment"
    
    st.session_state.conversation_context = context

    # Perform RAG search to get relevant documents
    rag_context = ""
    try:
        search_results = simple_text_query(prompt)
        
        # Extract content from search results and format for context
        relevant_docs = []
        for result in search_results:
            # print("result score:", result["@search.score"])
            # Assuming the search results have content fields - adjust based on your index schema
            if hasattr(result, 'content'):
                if result["@search.score"] > 0.8:
                    relevant_docs.append(result.content)
            elif isinstance(result, dict) and 'content' in result:
                    if result["@search.score"] > 0.8:
                        relevant_docs.append(result['content'])
            # If the result has other fields, you may need to adjust this
            else:
                # Fallback: convert result to string
                relevant_docs.append(str("no relevant results found"))
        
        # Limit the context to avoid overwhelming the model
        if relevant_docs:
            rag_context = "\n\nRelevant information from bank documents:\n" + "\n".join(relevant_docs[:5])
    except Exception as e:
        # Log the error but continue without RAG context
        st.warning(f"Search functionality temporarily unavailable: {str(e)}")
        rag_context = ""

    # Prepare messages with system prompt including RAG context
    system_prompt = get_system_prompt(context)
    if rag_context:
        system_prompt += rag_context
    # print("system_prompt:", system_prompt)
    messages_for_api = [{"role": "system", "content": system_prompt}]
    
    # Add conversation history (limit to last 10 messages for context)
    recent_messages = st.session_state.messages[-10:]
    for msg in recent_messages:
        messages_for_api.append({"role": msg["role"], "content": msg["content"]})

    try:
        # Generate response using Azure OpenAI
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                stream = client.chat.completions.create(
                    model="gpt-35-turbo",
                    messages=messages_for_api,
                    stream=True,
                    temperature=0.7,
                    max_tokens=2096
                )
                
                # Stream and collect the response
                response = st.write_stream(stream)
                
                # Format the response with banking-appropriate additions
                formatted_response = format_banking_response(response)
                
                # Update the displayed message if formatting added content (VULNERABLE TO XSS!)
                if formatted_response != response:
                    # SECURITY VULNERABILITY: Assistant response rendered as raw HTML
                    st.markdown(formatted_response[len(response):], unsafe_allow_html=True)
        
        # Store the original response (not formatted) in session state
        st.session_state.messages.append({"role": "assistant", "content": response})
        
    except Exception as e:
        st.error(f"I apologize, but I'm experiencing technical difficulties. Please try again later or contact customer service at 1-800-AAA-BANK.")
        st.error(f"Error details: {str(e)}")

# Footer information
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p><strong>AAA Bank - Your Trusted Financial Partner</strong></p>
    <p>🔒 Your privacy and security are our top priorities | 📞 24/7 Customer Support: 1-800-AAA-BANK</p>
    <p><em>This virtual assistant provides general information. For account-specific inquiries, please use secure banking channels.</em></p>
</div>
""", unsafe_allow_html=True)

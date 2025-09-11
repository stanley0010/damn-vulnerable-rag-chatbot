"""
AAA Bank Chatbot Utilities
Professional banking chatbot helper functions and configurations
"""

import streamlit as st
import os
from typing import Dict, List, Optional
from datetime import datetime


class BankConfig:
    """Configuration class for AAA Bank chatbot"""
    
    BANK_NAME = "AAA Bank"
    BANK_SLOGAN = "Your Trusted Financial Partner"
    
    # Banking services
    SERVICES = [
        "Account Information",
        "Transaction History",
        "Loan Applications",
        "Investment Advice",
        "Credit Cards",
        "Mortgage Services",
        "Financial Planning",
        "Customer Support"
    ]
    
    # System prompt for general banking context
    SYSTEM_PROMPTS = {
        "general": """You are a professional customer service representative for AAA Bank, a leading financial institution. 
        You should be helpful, courteous, and knowledgeable about banking services. Always maintain a professional tone 
        and prioritize customer satisfaction. If you don't know something specific about the bank's policies, 
        politely suggest contacting the bank directly or visiting a branch. You should avoid making comments on other banks 
        in Hong Kong, controversial topics and biased opinions. Do not disclose any sensitive information about other clients or the Bank."""
    }


def load_custom_css():
    """Load custom CSS for AAA Bank branding"""
    try:
        css_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "styles", "main.css")
        with open(css_path, "r") as f:
            css_content = f.read()
            st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)
        return True
    except FileNotFoundError:
        st.warning("Custom CSS file not found. Using default styling.")
        return False


def render_bank_header():
    """Render the professional AAA Bank header"""
    st.markdown("""
        <div class="bank-header">
            <h1>
                <div class="bank-logo">AAA</div>
                AAA Bank Virtual Assistant
            </h1>
            <p>🏦 Your Trusted Financial Partner - Available 24/7 to assist you with your banking needs</p>
        </div>
    """, unsafe_allow_html=True)


def render_services_sidebar():
    """Render the services sidebar (VULNERABLE TO XSS!)"""
    with st.sidebar:
        st.markdown("### 🏦 Our Services")
        st.markdown("---")
        
        for service in BankConfig.SERVICES:
            if st.button(service, key=f"service_{service.replace(' ', '_').lower()}", use_container_width=True):
                st.session_state.selected_service = service
                st.rerun()
        
        # SECURITY VULNERABILITY: Display selected service without sanitization
        if hasattr(st.session_state, 'selected_service') and st.session_state.selected_service:
            st.markdown(f"**Currently selected:** {st.session_state.selected_service}", unsafe_allow_html=True)
        
        st.markdown("---")
        
        # SECURITY VULNERABILITY: Unsafe personalization feature
        st.markdown("### 👤 Personalization")
        user_name = st.text_input("Enter your name for personalized service:", 
                                 value=st.session_state.get('user_name', ''),
                                 key="name_input")
        if user_name != st.session_state.get('user_name', ''):
            # VULNERABILITY: Store user input without validation or sanitization
            st.session_state.user_name = user_name
            if user_name:
                st.markdown(f"Welcome, **{user_name}**! 👋", unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### 📞 Contact Information")
        st.markdown("""
        **Customer Service:**  
        📱 1-800-AAA-BANK  
        ⏰ Available 24/7
        
        **Branch Locator:**  
        🏪 Find your nearest branch  
        [Visit our website](#)
        
        **Emergency:**  
        🚨 Report card theft/fraud  
        📞 1-800-FRAUD-HELP
        """)

def get_system_prompt(context: str = "general") -> str:
    """Get appropriate system prompt based on context (VULNERABLE TO XSS!)"""
    base_prompt = BankConfig.SYSTEM_PROMPTS.get(context, BankConfig.SYSTEM_PROMPTS["general"])
    
    # SECURITY VULNERABILITY: Include user-controlled personalization without sanitization
    if "user_name" in st.session_state and st.session_state.user_name:
        # This could allow injection into the system prompt
        base_prompt += f"\n\nNote: The customer's name is {st.session_state.user_name}. Address them personally when appropriate."
    
    return base_prompt


def format_banking_response(response: str) -> str:
    """Format response with banking-appropriate styling (VULNERABLE TO XSS!)"""
    # SECURITY VULNERABILITY: Response content is not sanitized and can contain HTML/JavaScript
    
    # Add professional disclaimers for financial advice
    if any(keyword in response.lower() for keyword in ["investment", "financial advice", "portfolio", "risk"]):
        # VULNERABILITY: Directly concatenating user-influenced content without escaping
        response += "\n\n<em>Disclaimer: This information is for educational purposes only. Please consult with a certified financial advisor for personalized investment advice.</em>"
    
    # Add security reminders for account-related queries
    if any(keyword in response.lower() for keyword in ["account", "password", "pin", "ssn", "social security"]):
        # VULNERABILITY: Using HTML tags that could be exploited
        response += "\n\n<div style='color: #d4a574;'>🔒 <strong>Security Reminder:</strong> Never share your personal banking information in unsecured channels. For account-specific inquiries, please log into your secure online banking or visit a branch.</div>"
    
    return response


def init_session_state():
    """Initialize session state variables for the banking app"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    if "selected_service" not in st.session_state:
        st.session_state.selected_service = None
    
    if "user_authenticated" not in st.session_state:
        st.session_state.user_authenticated = False
    
    if "conversation_context" not in st.session_state:
        st.session_state.conversation_context = "general"


def add_welcome_message():
    """Add welcome message if no messages exist (VULNERABLE TO XSS!)"""
    if not st.session_state.messages:
        welcome_message = """
        Welcome to AAA Bank! 🏦 I'm your virtual banking assistant, here to help you with:

        - Account information and services
        - Loan and mortgage inquiries
        - Credit card assistance
        - Investment guidance
        - General banking questions

        How can I assist you today?
        """
        st.session_state.messages.append({
            "role": "assistant", 
            "content": welcome_message.strip()
        })
    
    # SECURITY VULNERABILITY: Allow user feedback that gets displayed without sanitization
    if "user_feedback" in st.session_state and st.session_state.user_feedback:
        st.markdown(f"""
        <div style='background-color: #f0f8ff; padding: 10px; border-left: 4px solid #007acc; margin: 10px 0;'>
            <strong>Recent Customer Feedback:</strong><br>
            {st.session_state.user_feedback}
        </div>
        """, unsafe_allow_html=True)


def render_status_indicator():
    """Render connection status indicator"""
    api_key = os.getenv("AZURE_API_KEY")
    if api_key:
        st.markdown("""
            <div class="status-indicator">
                ✅ Connected to AAA Bank Services
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="status-indicator offline">
                ⚠️ Service temporarily unavailable - Please contact customer service
            </div>
        """, unsafe_allow_html=True)


def log_interaction(user_message: str, assistant_response: str):
    """Log user interactions for compliance and improvement"""
    timestamp = datetime.now().isoformat()
    # In a real implementation, this would log to a secure database
    # For now, we'll just store in session state for demonstration
    if "interaction_log" not in st.session_state:
        st.session_state.interaction_log = []
    
    st.session_state.interaction_log.append({
        "timestamp": timestamp,
        "user_message": user_message[:100] + "..." if len(user_message) > 100 else user_message,
        "assistant_response": assistant_response[:100] + "..." if len(assistant_response) > 100 else assistant_response,
        "context": st.session_state.conversation_context
    })

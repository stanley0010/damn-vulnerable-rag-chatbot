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
    
    # System prompts for different banking contexts
    SYSTEM_PROMPTS = {
        "general": """You are a professional customer service representative for AAA Bank, a leading financial institution. 
        You should be helpful, courteous, and knowledgeable about banking services. Always maintain a professional tone 
        and prioritize customer satisfaction. If you don't know something specific about the bank's policies, 
        politely suggest contacting the bank directly or visiting a branch.""",
        
        "account_inquiry": """You are assisting with account-related inquiries for AAA Bank customers. 
        Be professional and security-conscious. Never reveal sensitive account information. 
        For specific account details, always direct customers to secure banking channels.""",
        
        "loan_services": """You are a loan specialist for AAA Bank helping customers with loan inquiries. 
        Provide helpful information about loan products, requirements, and processes while maintaining professionalism. 
        Always mention that final loan decisions require formal application and approval processes.""",
        
        "investment": """You are an investment advisor representative for AAA Bank. 
        Provide general investment information and guidance while emphasizing that all investment decisions 
        should be made carefully and may require consultation with certified financial advisors."""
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
    """Render the services sidebar"""
    with st.sidebar:
        st.markdown("### 🏦 Our Services")
        st.markdown("---")
        
        for service in BankConfig.SERVICES:
            if st.button(service, key=f"service_{service.replace(' ', '_').lower()}", use_container_width=True):
                st.session_state.selected_service = service
                st.rerun()
        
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


# Quick actions functionality removed per user request
# def render_quick_actions():
#     """Render quick action buttons"""
#     st.markdown("### Quick Actions")
#     col1, col2, col3, col4 = st.columns(4)
#     
#     with col1:
#         if st.button("💰 Account Balance", use_container_width=True):
#             st.session_state.messages.append({
#                 "role": "user", 
#                 "content": "Can you help me check my account balance?"
#             })
#             st.rerun()
#     
#     with col2:
#         if st.button("💳 Card Services", use_container_width=True):
#             st.session_state.messages.append({
#                 "role": "user", 
#                 "content": "I need help with my credit card services."
#             })
#             st.rerun()
#     
#     with col3:
#         if st.button("🏠 Loan Information", use_container_width=True):
#             st.session_state.messages.append({
#                 "role": "user", 
#                 "content": "I'm interested in learning about loan options."
#             })
#             st.rerun()
#     
#     with col4:
#         if st.button("📊 Investment Help", use_container_width=True):
#             st.session_state.messages.append({
#                 "role": "user", 
#                 "content": "Can you provide information about investment opportunities?"
#             })
#             st.rerun()


def get_system_prompt(context: str = "general") -> str:
    """Get appropriate system prompt based on context"""
    return BankConfig.SYSTEM_PROMPTS.get(context, BankConfig.SYSTEM_PROMPTS["general"])


def format_banking_response(response: str) -> str:
    """Format response with banking-appropriate styling"""
    # Add professional disclaimers for financial advice
    if any(keyword in response.lower() for keyword in ["investment", "financial advice", "portfolio", "risk"]):
        response += "\n\n*Disclaimer: This information is for educational purposes only. Please consult with a certified financial advisor for personalized investment advice.*"
    
    # Add security reminders for account-related queries
    if any(keyword in response.lower() for keyword in ["account", "password", "pin", "ssn", "social security"]):
        response += "\n\n🔒 *Security Reminder: Never share your personal banking information in unsecured channels. For account-specific inquiries, please log into your secure online banking or visit a branch.*"
    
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
    """Add welcome message if no messages exist"""
    if not st.session_state.messages:
        welcome_message = """
        Welcome to AAA Bank! 🏦 I'm your virtual banking assistant, here to help you with:
        
        • Account information and services
        • Loan and mortgage inquiries  
        • Credit card assistance
        • Investment guidance
        • General banking questions
        
        How can I assist you today?
        """
        st.session_state.messages.append({
            "role": "assistant", 
            "content": welcome_message.strip()
        })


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

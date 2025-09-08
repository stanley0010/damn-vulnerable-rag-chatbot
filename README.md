# 🏦 AAA Bank Virtual Assistant

A professional banking chatbot application built with Streamlit and powered by Azure OpenAI. This virtual assistant provides customers with 24/7 support for banking inquiries, account services, and financial guidance.

## ✨ Features

- **Professional Banking Interface**: Clean, modern UI with AAA Bank branding
- **Contextual Conversations**: AI understands banking context and provides relevant responses
- **Service Categories**: Quick access to account services, loans, investments, and support
- **Security-Focused**: Professional disclaimers and security reminders
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **24/7 Availability**: Always available to assist customers

## 🏗️ Architecture

The application follows a modular design with clear separation of concerns:

```
damn-vulnerable-rag-chatbot/
├── streamlit_app.py          # Main application logic
├── utils/
│   └── bank_utils.py         # Banking utility functions and configurations
├── styles/
│   └── main.css              # Professional styling and branding
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Azure OpenAI API access
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd damn-vulnerable-rag-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   export AZURE_API_KEY="your-azure-openai-api-key"
   ```
   
   Or create a `.streamlit/secrets.toml` file:
   ```toml
   AZURE_API_KEY = "your-azure-openai-api-key"
   ```

4. **Run the application**
   ```bash
   streamlit run streamlit_app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

## 🔧 Configuration

### Environment Variables

- `AZURE_API_KEY`: Your Azure OpenAI API key (required)

### Customization

The application can be customized through the `utils/bank_utils.py` file:

- **Bank Information**: Update `BankConfig` class with your bank's details
- **Services**: Modify the `SERVICES` list to match your offerings
- **System Prompts**: Customize AI behavior for different contexts
- **Styling**: Edit `styles/main.css` for visual customization

## 🎨 UI Components

### Professional Features

- **Bank Header**: Professional branding with logo and tagline
- **Service Sidebar**: Quick access to banking services
- **Quick Actions**: One-click access to common requests
- **Status Indicators**: Connection status and service availability
- **Security Reminders**: Automatic disclaimers for sensitive topics

### Responsive Design

- Optimized for desktop and mobile devices
- Professional color scheme with AAA Bank branding
- Smooth animations and transitions
- Accessibility-friendly design

## 🛡️ Security Features

- **Professional Disclaimers**: Automatic addition of appropriate disclaimers
- **Security Reminders**: Warnings about sharing sensitive information
- **Secure Channel Recommendations**: Directing users to secure banking methods
- **Compliance Logging**: Interaction logging for regulatory compliance

## 🔧 Development

### Code Structure

- **`streamlit_app.py`**: Main application with chat interface and AI integration
- **`utils/bank_utils.py`**: Modular utility functions for banking features
- **`styles/main.css`**: Separated CSS for professional styling

### Key Functions

- `render_bank_header()`: Professional header with branding
- `render_services_sidebar()`: Banking services navigation
- `get_system_prompt()`: Context-aware AI prompts
- `format_banking_response()`: Professional response formatting
- `log_interaction()`: Compliance and analytics logging

## 🎯 Usage Examples

### Common Banking Queries

- "What's my account balance?"
- "How do I apply for a loan?"
- "Tell me about investment options"
- "I need help with my credit card"
- "Find the nearest branch"

### Quick Actions

The interface provides one-click access to:
- Account balance inquiries
- Card services
- Loan information
- Investment guidance

## 📞 Support

For technical support or questions about this application:

- **Customer Service**: 1-800-AAA-BANK
- **Technical Support**: Contact your system administrator
- **Emergency**: 1-800-FRAUD-HELP (card theft/fraud)

## 📝 License

This project is licensed under the terms specified in the LICENSE file.

## 🤝 Contributing

This is a professional banking application. Please follow your organization's development and security guidelines for any modifications.

---

**AAA Bank - Your Trusted Financial Partner** 🏦

# 🛡️ Phishing Awareness Training Platform

A comprehensive Flask-based security awareness training tool designed to help organizations educate employees about phishing threats through realistic simulated campaigns.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 📋 Overview

This platform enables security teams to conduct controlled phishing simulations, track employee responses, and provide immediate educational feedback. By simulating real-world phishing attacks in a safe environment, organizations can significantly improve their security posture and employee awareness.

## ✨ Features

- 📧 **Campaign Management** - Create and manage multiple phishing simulation campaigns
- 📊 **Real-time Analytics** - Track click rates, engagement metrics, and campaign performance
- 🎯 **Targeted Training** - Send customized phishing emails to specific employee groups
- 📈 **Detailed Reporting** - Comprehensive dashboards with statistics and insights
- 🎓 **Instant Education** - Immediate feedback and training when links are clicked
- 🔒 **Secure Tracking** - Token-based link tracking with SQLite database
- 📬 **SMTP Integration** - Send emails through any SMTP server

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- SMTP server access (Gmail, SendGrid, etc.)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/[your-username]/phishing-awareness-training.git
cd phishing-awareness-training
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 🔧 Configuration

### SMTP Setup

Configure your SMTP settings in `email_sender.py`:

```python
sender = EmailSender(
    smtp_server='smtp.gmail.com',
    smtp_port=587,
    username='your-email@gmail.com',
    password='your-app-password'
)
```

**Popular SMTP Providers:**
- **Gmail**: `smtp.gmail.com:587` (requires app password)
- **Outlook**: `smtp-mail.outlook.com:587`
- **SendGrid**: `smtp.sendgrid.net:587`

### Sending a Campaign

```python
from email_sender import EmailSender

sender = EmailSender('smtp.gmail.com', 587, 'user@example.com', 'password')
sender.send_campaign(campaign_id=1, base_url='http://localhost:5000')
```

## 📖 Usage Guide

### Creating a Campaign

1. Navigate to the dashboard
2. Click "Create New Campaign"
3. Enter campaign name and target email addresses
4. Select an email template
5. Launch the campaign

### Monitoring Results

- View real-time statistics on the campaign detail page
- Track individual employee responses
- Identify high-risk users who clicked links
- Generate reports for security training programs

## 🗄️ Database Schema

The application uses SQLite with the following structure:

**campaigns**
- `id` - Campaign identifier
- `name` - Campaign name
- `created_at` - Creation timestamp
- `status` - Campaign status (draft/sent)

**targets**
- `id` - Target identifier
- `campaign_id` - Associated campaign
- `email` - Target email address
- `token` - Unique tracking token
- `clicked` - Click status (0/1)
- `clicked_at` - Click timestamp

## 📁 Project Structure

```
phishing-awareness-training/
├── app.py                          # Main Flask application
├── email_sender.py                 # SMTP email functionality
├── requirements.txt                # Python dependencies
├── README.md                       # Documentation
├── phishing_training.db           # SQLite database (auto-generated)
└── templates/
    ├── index.html                 # Dashboard
    ├── campaigns.html             # Campaign list
    ├── create_campaign.html       # Campaign creation form
    ├── campaign_detail.html       # Campaign analytics
    └── awareness.html             # Educational page
```

## ⚠️ Important Legal & Ethical Considerations

**This tool is for AUTHORIZED security training purposes ONLY.**

### Requirements:
- ✅ Obtain explicit written permission from organization leadership
- ✅ Only target employees within your own organization
- ✅ Coordinate with HR, Legal, and IT departments
- ✅ Comply with all applicable laws and regulations
- ✅ Provide immediate education when links are clicked
- ✅ Use only on internal networks with proper security controls

### Prohibited Uses:
- ❌ Targeting individuals outside your organization
- ❌ Malicious phishing or credential harvesting
- ❌ Unauthorized testing without proper approval
- ❌ Any illegal or unethical activities

## 🔒 Security Best Practices

- Run the application on internal networks only
- Use HTTPS in production environments
- Implement authentication for the admin interface
- Regularly update dependencies
- Secure the SQLite database with appropriate permissions
- Use environment variables for sensitive credentials
- Monitor and log all campaign activities

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with Flask web framework
- Inspired by enterprise security awareness training programs
- Designed to help organizations improve their security posture

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Disclaimer**: This tool is provided for educational and authorized security training purposes only. Users are responsible for ensuring compliance with all applicable laws, regulations, and organizational policies. The authors assume no liability for misuse of this software.

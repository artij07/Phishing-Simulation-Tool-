import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import sqlite3

class EmailSender:
    def __init__(self, smtp_server, smtp_port, username, password):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password
    
    def send_campaign(self, campaign_id, base_url):
        conn = sqlite3.connect('phishing_training.db')
        c = conn.cursor()
        c.execute('SELECT email, token FROM targets WHERE campaign_id = ?', (campaign_id,))
        targets = c.fetchall()
        
        for email, token in targets:
            self.send_email(email, token, base_url)
        
        c.execute('UPDATE campaigns SET status = ? WHERE id = ?', ('sent', campaign_id))
        conn.commit()
        conn.close()
    
    def send_email(self, to_email, token, base_url):
        msg = MIMEMultipart('alternative')
        msg['Subject'] = 'Important: Security Update Required'
        msg['From'] = self.username
        msg['To'] = to_email
        
        tracking_link = f"{base_url}/track/{token}"
        
        html = f"""
        <html>
          <body>
            <p>Dear Employee,</p>
            <p>We have detected unusual activity on your account. Please verify your credentials immediately.</p>
            <p><a href="{tracking_link}">Click here to verify your account</a></p>
            <p>This link will expire in 24 hours.</p>
            <p>IT Security Team</p>
          </body>
        </html>
        """
        
        part = MIMEText(html, 'html')
        msg.attach(part)
        
        with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
            server.starttls()
            server.login(self.username, self.password)
            server.send_message(msg)

from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import datetime
import sqlite3
import secrets
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(16)

def init_db():
    conn = sqlite3.connect('phishing_training.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS campaigns
                 (id INTEGER PRIMARY KEY, name TEXT, created_at TEXT, status TEXT)''')
    c.execute('''CREATE TABLE IF NOT EXISTS targets
                 (id INTEGER PRIMARY KEY, campaign_id INTEGER, email TEXT, 
                  token TEXT, clicked INTEGER DEFAULT 0, clicked_at TEXT,
                  submitted_data INTEGER DEFAULT 0)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/campaigns')
def campaigns():
    conn = sqlite3.connect('phishing_training.db')
    c = conn.cursor()
    c.execute('SELECT * FROM campaigns ORDER BY created_at DESC')
    campaigns = c.fetchall()
    conn.close()
    return render_template('campaigns.html', campaigns=campaigns)

@app.route('/campaign/<int:campaign_id>')
def campaign_detail(campaign_id):
    conn = sqlite3.connect('phishing_training.db')
    c = conn.cursor()
    c.execute('SELECT * FROM campaigns WHERE id = ?', (campaign_id,))
    campaign = c.fetchone()
    c.execute('SELECT * FROM targets WHERE campaign_id = ?', (campaign_id,))
    targets = c.fetchall()
    conn.close()
    return render_template('campaign_detail.html', campaign=campaign, targets=targets)

@app.route('/create_campaign', methods=['GET', 'POST'])
def create_campaign():
    if request.method == 'POST':
        name = request.form['name']
        emails = request.form['emails'].split('\n')
        template = request.form['template']
        
        conn = sqlite3.connect('phishing_training.db')
        c = conn.cursor()
        c.execute('INSERT INTO campaigns (name, created_at, status) VALUES (?, ?, ?)',
                  (name, datetime.now().isoformat(), 'draft'))
        campaign_id = c.lastrowid
        
        for email in emails:
            email = email.strip()
            if email:
                token = secrets.token_urlsafe(32)
                c.execute('INSERT INTO targets (campaign_id, email, token) VALUES (?, ?, ?)',
                          (campaign_id, email, token))
        
        conn.commit()
        conn.close()
        return redirect(url_for('campaign_detail', campaign_id=campaign_id))
    
    return render_template('create_campaign.html')

@app.route('/track/<token>')
def track_click(token):
    conn = sqlite3.connect('phishing_training.db')
    c = conn.cursor()
    c.execute('UPDATE targets SET clicked = 1, clicked_at = ? WHERE token = ?',
              (datetime.now().isoformat(), token))
    conn.commit()
    conn.close()
    return render_template('awareness.html')

@app.route('/api/stats/<int:campaign_id>')
def campaign_stats(campaign_id):
    conn = sqlite3.connect('phishing_training.db')
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM targets WHERE campaign_id = ?', (campaign_id,))
    total = c.fetchone()[0]
    c.execute('SELECT COUNT(*) FROM targets WHERE campaign_id = ? AND clicked = 1', (campaign_id,))
    clicked = c.fetchone()[0]
    conn.close()
    
    return jsonify({
        'total': total,
        'clicked': clicked,
        'click_rate': round((clicked / total * 100) if total > 0 else 0, 2)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)

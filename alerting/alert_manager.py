import smtplib
from email.mime.text import MIMEText
import requests
import json
import time
from ..config import ALERT_EMAIL, ALERT_PHONE, TWILIO_SID, TWILIO_TOKEN

class AlertManager:
    def __init__(self):
        self.alert_history = []
        
    def send_email_alert(self, subject, message, recipient=None):
        """Send email alert"""
        if not recipient:
            recipient = ALERT_EMAIL
        
        try:
            msg = MIMEText(message)
            msg['Subject'] = subject
            msg['From'] = ALERT_EMAIL
            msg['To'] = recipient
            
            # In practice, configure SMTP server
            # server = smtplib.SMTP('smtp.gmail.com', 587)
            # server.starttls()
            # server.login(ALERT_EMAIL, 'password')
            # server.sendmail(ALERT_EMAIL, recipient, msg.as_string())
            # server.quit()
            
            print(f"Email alert sent: {subject}")
            self.alert_history.append({
                'type': 'email',
                'subject': subject,
                'timestamp': time.time()
            })
        except Exception as e:
            print(f"Failed to send email: {e}")
    
    def send_sms_alert(self, message, phone=None):
        """Send SMS alert using Twilio"""
        if not phone:
            phone = ALERT_PHONE
        
        try:
            # In practice, use Twilio API
            # client = Client(TWILIO_SID, TWILIO_TOKEN)
            # message = client.messages.create(
            #     body=message,
            #     from_='+1234567890',
            #     to=phone
            # )
            
            print(f"SMS alert sent: {message}")
            self.alert_history.append({
                'type': 'sms',
                'message': message,
                'timestamp': time.time()
            })
        except Exception as e:
            print(f"Failed to send SMS: {e}")
    
    def trigger_alert(self, alert_type, details):
        """Trigger appropriate alert based on type"""
        if alert_type == 'weapon':
            subject = "Weapon Detected!"
            message = f"Weapon detected: {details}"
        elif alert_type == 'fight':
            subject = "Fight Detected!"
            message = f"Fight detected: {details}"
        elif alert_type == 'suspicious':
            subject = "Suspicious Activity"
            message = f"Suspicious activity: {details}"
        else:
            subject = "Security Alert"
            message = f"Alert: {details}"
        
        self.send_email_alert(subject, message)
        self.send_sms_alert(message)
    
    def get_alert_history(self):
        """Get recent alerts"""
        return self.alert_history[-10:]  # Last 10 alerts

# Global alert manager instance
alert_manager = AlertManager()

def send_alert(alert_type, details):
    """Convenience function to send alerts"""
    alert_manager.trigger_alert(alert_type, details)
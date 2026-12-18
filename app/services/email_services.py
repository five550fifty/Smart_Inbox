from datetime import datetime
from app.models.email import Email

class EmailService:
    def __init__(self):
        self.emails = [
            Email(
                sender="example@example.com",
                recipient="recipient@example.com",
                subject="Subject",
                body="Body",
                timestamp=datetime.now(),
                date=datetime.now(),
                is_import=True,
                is_read=False
            )
        ]
    def get_emails(self):
        return self.emails
    
def get_important_emails(self):
    return [email for email in self.emails if email.is_import]

def get_unread_emails(self):
    return [email for email in self.emails if not email.is_read]


def get_email_by_id(self, email_id):
    if 0 <= email_id < len(self.emails):
        return self.emails[email_id]
    return None


def mark_email_as_read(self, email_id):
    email = self.get_email_by_id(email_id)
    if email:
        email.is_read = True
        return True
    return False


def mark_email_as_important(self, email_id):
    email = self.get_email_by_id(email_id)
    if email:
        email.is_import = True
        return True
    return False


def mark_email_as_unimportant(self, email_id):
    email = self.get_email_by_id(email_id)
    if email:
        email.is_import = False
        return True
    return False

def mark_email_as_read_unimportant(self, email_id):
    email = self.get_email_by_id(email_id)
    if email:
        email.is_read = True
        email.is_import = False
        return True
    return False
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Email:
    sender: str
    recipient: str
    subject: str
    body: str
    timestamp: datetime
    date: datetime
    is_import: bool = False
    is_read: bool = False
    
email = Email(
    sender="example@example.com",
    recipient="recipient@example.com",
    subject="Subject",
    body="Body",
    timestamp=datetime.now(),
    date=datetime.now(),
    is_import=True,
    is_read=False
)
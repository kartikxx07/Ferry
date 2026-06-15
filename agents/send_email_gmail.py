import base64
import logging
import httplib2
from email.mime.text import MIMEText
from googleapiclient.discovery import build

logger = logging.getLogger(__name__)


def _build_service(credentials):
    http = credentials.authorize(httplib2.Http())
    return build('gmail', 'v1', http=http)


def create_message(to, subject, body_text):
    message = MIMEText(body_text)
    message['to'] = to
    message['subject'] = subject
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    return {'raw': raw}


def send_message(credentials, message, user_id='me'):
    """Send an email message using Gmail API.

    Args:
      credentials: oauth2client Credentials object with Gmail scopes.
      message: dict as returned by `create_message`.
      user_id: user id string (default 'me').

    Returns:
      API response for sent message.
    """
    try:
        service = _build_service(credentials)
        sent = service.users().messages().send(userId=user_id, body=message).execute()
        logger.info('Message sent: %s', sent.get('id'))
        return sent
    except Exception:
        logger.exception('Failed to send message')
        raise

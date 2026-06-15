import base64
from EmailState import EmailState

class ExtractFromHistory:
    def __init__(self, gmail_client):
        self.gmail = gmail_client
        self.last_history_id = None  # track it here

    def extract_message_ids(self, new_history_id):
        if self.last_history_id is None:
            # First notification — nothing to diff against yet
            self.last_history_id = new_history_id
            print(f"Initialized history tracking at id={new_history_id}")
            return []

        response = (
            self.gmail.users()
            .history()
            .list(userId="me", startHistoryId=self.last_history_id)
            .execute()
        )

        self.last_history_id = new_history_id  # advance the cursor

        message_ids = []
        for history_record in response.get("history", []):
            for added in history_record.get("messagesAdded", []):
                message = added.get("message")
                if message:
                    message_ids.append(message["id"])

        return message_ids
    
    def extract_email_state(self, message_id):
        import base64

def extract_email_state(self, message_id):
    response = (
        self.gmail.users()
        .messages()
        .get(userId="me", id=message_id, format="full")
        .execute()
    )

    payload = response.get("payload", {})
    headers = payload.get("headers", [])

    # --- helper to extract header values ---
    def get_header(name):
        for h in headers:
            if h.get("name", "").lower() == name.lower():
                return h.get("value")
        return None

    sender = get_header("From")
    subject = get_header("Subject")
    date = get_header("Date")
    thread_id = response.get("threadId")
    label_id = response.get()

    # --- extract body (handles plain + multipart) ---
    def extract_body(payload):
        if "parts" in payload:
            for part in payload["parts"]:
                if part.get("mimeType") == "text/plain" and "data" in part.get("body", {}):
                    data = part["body"]["data"]
                    return base64.urlsafe_b64decode(data).decode("utf-8", errors="ignore")

        body = payload.get("body", {}).get("data")
        if body:
            return base64.urlsafe_b64decode(body).decode("utf-8", errors="ignore")

        return ""

    body = extract_body(payload)
    EmailState(sender = sender, subject = subject, label = None, message = body, timestamp = date, persona = None, thread_id = thread_id)

   
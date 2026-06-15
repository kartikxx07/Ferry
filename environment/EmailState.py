class EmailState:

    def __init__(self, sender, subject, label, message, timestamp, persona, thread_id):
        self.sender = sender
        self.subject = subject
        self.label = label
        self.message = message
        self.timestamp = timestamp
        self.persona = persona
        self.thread_id = thread_id

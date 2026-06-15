class GmailWatcher:
    def __init__(self, email, gmail_client):
        self.email = email
        self.gmail = gmail_client 
        
    def watch_email(self):
        
        topic_name = "projects/email-assistant-498918/topics/gmail-topic"
        
        request = {
            'labelIds': ['INBOX'],
            'topicName': topic_name,
            'labelFilterBehavior': 'INCLUDE'
        }
        
        try:
            # 2. Execute the watch request using the instance's email and client
            response = self.gmail.users().watch(userId=self.email, body=request).execute()
            print(f"Successfully watching {self.email}!")
            print(f"Expiration: {response.get('expiration')}")
            return response
            
        except Exception as e:
            print(f"Failed to start watch for {self.email}: {e}")
            return None
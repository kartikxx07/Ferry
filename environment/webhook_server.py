import base64
import json
from flask import Flask, request
from gmail_context import get_extractor

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def receive_gmail_notification():
    """
    This is the endpoint that Google Pub/Sub hits via your Ngrok link
    whenever a change happens in your Gmail inbox.
    """
    try:
        # 1. Parse the incoming JSON wrapper from Pub/Sub
        envelope = request.get_json()
        if not envelope:
            return "Bad Request: No JSON payload found", 400

        # 2. Extract the actual pubsub message object
        pubsub_message = envelope.get('message')
        if not pubsub_message:
            return "Bad Request: Missing message field", 400

        # 3. Decode the message payload
        if 'data' in pubsub_message:
            raw_data = base64.b64decode(pubsub_message['data']).decode('utf-8')
            print(f"\n--- New Message Received ---")
            print(f"Raw content: '{raw_data}'")
            
            # Safe JSON Parsing
            try:
                notification_payload = json.loads(raw_data)
                print("📩 Received Structured Gmail Notification:")
                print(json.dumps(notification_payload, indent=2))
                
                history_id = notification_payload.get('historyId')
                if not history_id:
                    print('Warning: notification payload missing historyId')
                    return 'OK', 200

                try:
                    extractor = get_extractor()
                except RuntimeError as err:
                    print(f'Error: {err}')
                    return str(err), 500

                message_ids = extractor.extract_message_ids(history_id)
                if(message_ids):
                    print(f"Extracted message IDs from history: {message_ids}")
                else:
                    print("No new messages")
                email_address = notification_payload.get('emailAddress')
                
            except json.JSONDecodeError:
                print("ℹ️ Notification data was plain text, not JSON (likely a Google verification/test ping).")

        # 4. CRITICAL: Always return a 200 OK to Google so it stops retrying!
        return "OK", 200

    except Exception as e:
        print(f"Error processing webhook: {e}")
        return "Internal Error", 500

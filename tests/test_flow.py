import threading
import time
import logging

from pubsub import PubSub

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')


class MockService:
    def __init__(self):
        self._history_calls = 0
        self._messages = {
            'm1': {'id': 'm1', 'snippet': 'Test email 1'},
            'm2': {'id': 'm2', 'snippet': 'Test email 2'},
        }

    class Users:
        def __init__(self, outer):
            self.outer = outer

        def getProfile(self):
            class Req:
                def __init__(self, outer):
                    self.outer = outer

                def execute(self):
                    return {'historyId': '100'}

            return Req(self.outer)

        def history(self):
            outer = self.outer

            class Req:
                def __init__(self, outer):
                    self.outer = outer

                def list(self, userId, startHistoryId):
                    self.start = startHistoryId
                    return self

                def execute(inner_self):
                    # On first call, return one added message, then nothing
                    outer._history_calls += 1
                    if outer._history_calls == 1:
                        return {
                            'history': [
                                {'messagesAdded': [{'message': {'id': 'm1'}}]}
                            ],
                            'historyId': '101'
                        }
                    elif outer._history_calls == 2:
                        return {
                            'history': [
                                {'messagesAdded': [{'message': {'id': 'm2'}}]}
                            ],
                            'historyId': '102'
                        }
                    else:
                        return {}

            return Req(outer)

        def messages(self):
            outer = self.outer

            class Req:
                def get(self, userId, id, format):
                    class Exec:
                        def __init__(self, outer, id):
                            self.outer = outer
                            self.id = id

                        def execute(self):
                            return self.outer._messages.get(self.id, {'id': self.id, 'snippet': ''})

                    return Exec(outer, id)

            return Req()

    def users(self):
        return MockService.Users(self)


def run_simulation():
    pub = PubSub()
    received = []

    def on_new_email(msg):
        logging.info('TEST: Received published email id=%s snippet=%s', msg.get('id'), msg.get('snippet'))
        received.append(msg)

    pub.subscribe('new_email', on_new_email)

    mock_service = MockService()

    # Simulate two polling iterations similar to ReadEmailWatcher.start loop
    service = mock_service
    last_history_id = '100'

    for _ in range(2):
        resp = service.users().history().list(userId='me', startHistoryId=last_history_id).execute()
        if 'history' in resp and resp['history']:
            for h in resp['history']:
                for ma in h.get('messagesAdded', []):
                    msg_id = ma['message']['id']
                    msg = service.users().messages().get(userId='me', id=msg_id, format='full').execute()
                    pub.publish('new_email', msg)
            if 'historyId' in resp:
                last_history_id = resp['historyId']
        time.sleep(0.5)

    print('Simulation complete, received count:', len(received))


if __name__ == '__main__':
    run_simulation()

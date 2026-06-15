from extract_from_history import ExtractFromHistory

_gmail_client = None
_extractor = None


def init_context(client):
    global _gmail_client, _extractor

    if _gmail_client is not None:
        print("Warning: init_context called again — reinitializing context.")

    _gmail_client = client
    _extractor = ExtractFromHistory(client)
    print("Gmail context initialized.")


def get_client():
    if _gmail_client is None:
        raise RuntimeError(
            "Gmail client is not initialized. Call init_context(client) first."
        )
    return _gmail_client


def get_extractor():
    if _extractor is None:
        raise RuntimeError(
            "Gmail extractor is not initialized. Call init_context(client) first."
        )
    return _extractor
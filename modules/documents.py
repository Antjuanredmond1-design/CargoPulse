# modules/documents.py

# In-memory document tracking (temporary until DB integration)
load_documents = {}
activity_log = []


def get_docs_status(load_id):
    """
    Returns the document completion status for a load.
    """
    return load_documents.get(load_id, {
        "rate_confirmation": False,
        "bol": False,
        "pod": False,
        "invoice": False
    })


def mark_document_complete(load_id, document_name):
    """
    Mark a specific document as complete.
    """
    if load_id not in load_documents:
        load_documents[load_id] = {
            "rate_confirmation": False,
            "bol": False,
            "pod": False,
            "invoice": False
        }

    if document_name in load_documents[load_id]:
        load_documents[load_id][document_name] = True
        log_action(f"Document '{document_name}' marked complete for load {load_id}")
        return True

    return False


def all_docs_complete(load_id):
    """
    Check if all documents are complete for a load.
    """
    docs = get_docs_status(load_id)
    return all(docs.values())


def log_action(message):
    """
    Log activity in memory.
    """
    activity_log.append(message)
    print(f"[LOG] {message}")
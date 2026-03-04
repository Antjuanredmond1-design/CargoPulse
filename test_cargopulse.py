# test_cargopulse.py
from modules.documents import initialize_load_docs

def test_documents():
    result = initialize_load_docs(1, 101)
    assert result == True
    print("Documents test passed.")

if __name__ == "__main__":
    test_documents()
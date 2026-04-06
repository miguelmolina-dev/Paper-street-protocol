import os
import sqlite3
from db import save_message, get_all_messages, clear_messages

def test_database_operations():
    # Make sure we're starting clean for the test
    clear_messages()

    # Test saving
    save_message("user", "Test message")
    messages = get_all_messages()
    assert len(messages) == 1
    assert messages[0]["role"] == "user"
    assert messages[0]["content"] == "Test message"

    # Test clearing
    clear_messages()
    messages = get_all_messages()
    assert len(messages) == 0

def test_imports():
    try:
        import app
        import crew_execution
        assert True
    except ImportError:
        assert False

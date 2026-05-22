"""
Unit tests for 02.Base85
"""

import base85ed


def test_shorts_encode():
    """
    Test trivial short encodes
    """
    assert base85ed.encode(b"1") == b"F#"
    assert base85ed.encode(b"12") == b"F){"
    assert base85ed.encode(b"123") == b"F)}j"
    assert base85ed.encode(b"1234") == b"F)}kW"


def test_shorts_decode():
    """
    Test trivial short decodes
    """
    assert base85ed.decode(b"F#") == b"1"
    assert base85ed.decode(b"F){") == b"12"
    assert base85ed.decode(b"F)}j") == b"123"
    assert base85ed.decode(b"F)}kW") == b"1234"


def test_empty_data():
    """
    Test edge case with empty bytes input
    """
    assert base85ed.encode(b"") == b""
    assert base85ed.decode(b"") == b""


def test_roundtrip_text():
    """
    Test that decoding an encoded string returns the exact original text
    """
    original = b"Hello, World! This is a longer string."
    encoded = base85ed.encode(original)
    decoded = base85ed.decode(encoded)
    assert decoded == original


def test_roundtrip_binary():
    """
    Test roundtrip with pure binary data (all possible byte values)
    """
    # Create a bytes object containing values from 0 to 255
    original = bytes(range(256))
    encoded = base85ed.encode(original)
    decoded = base85ed.decode(encoded)
    assert decoded == original


def test_multiple_chunks():
    """
    Test data that spans across multiple 4-byte chunks
    """
    # 5 bytes : 1 full chunk (4 bytes) + 1 partial chunk (1 byte)
    original = b"12345"
    assert base85ed.decode(base85ed.encode(original)) == original

    # 8 bytes : exactly 2 full chunks
    original = b"12345678"
    assert base85ed.decode(base85ed.encode(original)) == original
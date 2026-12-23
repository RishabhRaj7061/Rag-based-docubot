# Tests for examples/chunking_demo.py

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'examples'))

from chunking_demo import chunk_text


def test_short_text_is_one_chunk():
    assert chunk_text('hello', chunk_size=120, overlap=30) == ['hello']


def test_chunks_overlap():
    chunks = chunk_text('abcdefghij', chunk_size=4, overlap=2)
    assert chunks[0] == 'abcd'
    assert chunks[1] == 'cdef'


def test_overlap_must_be_smaller_than_chunk():
    try:
        chunk_text('abc', chunk_size=2, overlap=2)
    except ValueError:
        return
    raise AssertionError('expected ValueError')

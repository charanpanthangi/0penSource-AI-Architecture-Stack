from rag.chunking import simple_chunk


def test_simple_chunk() -> None:
    chunks = simple_chunk("hello world " * 300, chunk_size=100, overlap=10)
    assert len(chunks) > 1

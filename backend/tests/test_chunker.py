from backend.app.rag.chunker import DocumentChunker

text = """
VPN Troubleshooting Guide

Step 1

Restart VPN.

Step 2

Check credentials.

Step 3

Reconnect.
""" * 100

chunker = DocumentChunker()

chunks = chunker.split(text)

print(len(chunks))

print(chunks[0][:200])
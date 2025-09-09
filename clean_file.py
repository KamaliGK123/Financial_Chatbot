import pathlib

file = pathlib.Path(r"C:\financial_chatbot\streamlit_app.py")

# Read raw, strip null bytes
content = file.read_bytes().replace(b"\x00", b"")

# Write back as clean UTF-8
file.write_text(content.decode("utf-8", errors="ignore"), encoding="utf-8")

print("✅ Cleaned streamlit_app.py (removed null bytes and saved as UTF-8).")

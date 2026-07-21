from pathlib import Path

def save_uploaded_pdf(uploaded_file):
    save_path = Path("data/pdfs") / uploaded_file.name

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return save_path
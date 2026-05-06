import re

def clean_text(text):
    """
    This function cleans the input text by:
    - converting to lowercase
    - removing special characters
    - removing extra spaces
    """

    # 1. Convert to lowercase
    text = text.lower()

    # 2. Remove special characters (keep only letters and numbers)
    text = re.sub(r'[^a-z0-9\s]', ' ', text)

    # 3. Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()

    return text
def clean_text(text):
    text = str(text).lower()                  # Lowercase
    text = re.sub(r'https?://\S+|www\.\S+', '', text)  # URLs
    text = re.sub(r'@\w+', '', text)           # Mentions
    text = re.sub(r'#(\w+)', r'\1', text)      # Hashtag symbol
    text = re.sub(r'\d+', '', text)            # Numbers
    text = re.sub(r'[^\w\s]', '', text)        # Punctuation
    text = re.sub(r'\s+', ' ', text).strip()  # Extra spaces

    return text

clean_text

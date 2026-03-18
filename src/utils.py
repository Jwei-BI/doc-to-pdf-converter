import os

def is_directory(path):
    """Check if the given path is a directory."""
    return os.path.isdir(path)

def list_doc_files(directory):
    """List all .doc and .docx files in the given directory."""
    if not is_directory(directory):
        raise ValueError(f"The path {directory} is not a directory.")
    
    return [f for f in os.listdir(directory) if f.endswith('.doc') or f.endswith('.docx')]

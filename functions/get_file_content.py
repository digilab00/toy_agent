from pathlib import Path
import os
from config import *

def get_file_content(working_dir: str, file_path: str) -> str:
    try:
        abs_path = Path(working_dir).absolute()
        target_dir = Path(abs_path / file_path).resolve()
        valid_target_dir = Path(os.path.commonpath([abs_path, target_dir])) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not target_dir.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'
    
        with open(target_dir, 'r') as f:
            content = f.read(MAX_CHARS)
            if f.read(MAX_CHARS):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception as e:
        return f'Error: {e}'

    return content
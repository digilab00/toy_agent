from pathlib import Path
import os

def write_file(working_dir: str, file_path: str, content: str) -> str:
    try:
        abs_path = Path(working_dir).absolute()
        target_dir = Path(abs_path / file_path).resolve()
        valid_target_dir = Path(os.path.commonpath([abs_path, target_dir])) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if target_dir.is_dir():
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        with open(target_dir, 'w') as f:
            f.write(content)
        
    except Exception as e:
        return f'Error: {e}'
        
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
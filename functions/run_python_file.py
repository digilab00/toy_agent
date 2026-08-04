from pathlib import Path
import os
import subprocess

def run_python_file(
    working_dir: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = Path(working_dir).absolute()
        target_dir = Path(abs_path / file_path).resolve()
        valid_target_dir = Path(os.path.commonpath([abs_path, target_dir])) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not target_dir.is_file():
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ['python', target_dir]
        if args:
            command.extend(args)
        completed_process = subprocess.run(
            command,
            check=True,
            text=True,
            timeout=30,
            capture_output=True
        )
        output = ''
        if completed_process.returncode != 0:
            output += f'Process exited with code {completed_process.returncode}'
        if completed_process.stdout == None and completed_process.stderr == None:
            output += '\nNo output produced'
        output += f'\nSTDOUT: {completed_process.stdout}'
        output += f'\nSTDERR: {completed_process.stderr}'

        return output
    except Exception as e:
        return f'Error: {e}'
        
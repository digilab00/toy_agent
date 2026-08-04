from pathlib import Path
import os



def get_files_info(working_dir: str, dir: str = '.') -> str:
    try:
        abs_path = Path(working_dir).absolute()
        target_dir = Path(abs_path / dir).resolve()
        valid_target_dir = Path(os.path.commonpath([abs_path, target_dir])) == abs_path

        if not valid_target_dir:
            return f'Error: Cannot list "{dir}" as it is not permissble to access'
        if not os.path.isdir(target_dir):
            return f'Error: "{dir}" is not a directory'

        for item in target_dir.iterdir():
            item_info = ' '
            item_info += f'- {item.name}: '
            item_info += f'file_size={item.stat().st_size} bytes, '
            if item.is_dir():
                item_info += 'is_dir=True'
            else:
                item_info += 'is_dir=False'
            print(f'Results for \'{target_dir.name}\' directory:')
            print(item_info)

        return f'Success: "{dir}" is within the working directory'
    except Exception as e:
        return f'Error: {e}'

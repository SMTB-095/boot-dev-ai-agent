import os


def get_files_info(working_dir: str, dir: str = ".") -> str:
    try:
        working_dir_absolute: str = os.path.abspath(working_dir)
        target_directory: str = os.path.normpath(
            os.path.join(working_dir_absolute, dir)
        )
        common_path: str = os.path.commonpath(
            [working_dir_absolute, target_directory]
        )
        if not os.path.isdir(target_directory):
            return f'Error: "{dir}" is not a directory'
        elif common_path != working_dir_absolute:
            return (f'Error: Cannot list "{dir}" as it is outside the '
                    'permitted directory')

        return f'Success: "{dir}" is a valid directory'

    except Exception as e:
        return f"Error: Python error of {e}"

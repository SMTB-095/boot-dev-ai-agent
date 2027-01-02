import os
from constants import MAX_CHARS
from functions.check_path import check_path


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        working_dir_absolute: str = os.path.abspath(working_directory)
        target_directory: str = os.path.normpath(
            os.path.join(working_dir_absolute, file_path)
        )
        item_check_status: str | None = check_path(
            working_dir_absolute, target_directory, "file"
        )

        if item_check_status is not None:
            return item_check_status

        with open(target_directory, "r") as f:
            file_content_string: str = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string

    except Exception as e:
        return f"Python error of: {e}"

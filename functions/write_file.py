import os
from functions.check_path import check_path


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_working_directory: str = os.path.abspath(working_directory)
        abs_target_directory: str = os.path.normpath(
            os.path.join(abs_working_directory, file_path)
        )
        item_check_status: str | None = check_path(
            abs_working_directory, abs_target_directory, "existing"
        )

        if item_check_status is not None:
            return item_check_status

        os.makedirs(os.path.dirname(abs_target_directory), exist_ok=True)

        with open(abs_target_directory, "w") as f:
            f.write(content)

        return (
            f'successfully wrote to "{file_path}" ({len(content)}'
            ' characters written)'
        )
    except Exception as e:
        return f"Error: {e}"

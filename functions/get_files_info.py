import os
from functions.check_path import check_path


def get_content_info(target_dir: str, contents: list[str]) -> str:
    content_info: list[str] = []
    for content in contents:
        content_path: str = os.path.join(target_dir, content)
        is_dir = f"is_dir={os.path.isdir(content_path)}"
        content_size = f"file_size={os.path.getsize(content_path)}"
        content_info.append(
            f"- {content}: {is_dir}, {content_size}"
        )

    return "\n".join(content_info)


def get_files_info(working_dir: str, dir: str = ".") -> str:
    try:
        working_dir_absolute: str = os.path.abspath(working_dir)
        target_directory: str = os.path.normpath(
            os.path.join(working_dir_absolute, dir)
        )
        item_check: str | None = check_path(
            working_dir_absolute,
            target_directory
        )

        if item_check is not None:
            return item_check

        return get_content_info(target_directory, os.listdir(target_directory))

    except Exception as e:
        return f"Error: Python error of {e}"

import os


def check_path(
        working_dir: str, target_dir: str,
        check_type: str = "dir") -> str | None:
    common_path: str = os.path.commonpath(
        [working_dir, target_dir]
    )

    if common_path != working_dir:
        return (f'Error: Cannot list "{target_dir}" as it is outside the '
                'permitted directory')
    elif check_type == "dir" and not os.path.isdir(target_dir):
        return f'Error: "{target_dir}" is not a directory'
    elif check_type == "file" and not os.path.isfile(target_dir):
        return (
            f'Error: Cannot write to "{target_dir}" as it is outside the '
            'permitted working directory'
        )
    elif check_type == "existing" and os.path.isdir(target_dir):
        return (
            f'Error: Cannot write to "{target_dir}" as it is a directory'
        )
    else:
        return None

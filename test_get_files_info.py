from functions.get_files_info import get_files_info


def main():
    print("Results for current directory:")
    print(get_files_info("calculator", "."))
    print("Results for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))
    print("result for '../' directory:")
    print(get_files_info("calculator", "../"))


if __name__ == "__main__":
    main()

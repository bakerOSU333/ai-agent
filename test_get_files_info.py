from functions.get_files_info import get_files_info


def main():
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(" " + "\n ".join(result.splitlines()))
    print()

    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    print(" " + "\n ".join(result.splitlines()))
    print()

    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(" " + "\n ".join(result.splitlines()))
    print()

    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(" " + "\n ".join(result.splitlines()))
    print()


if __name__ == "__main__":
    main()
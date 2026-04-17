def main():
    while True:
        match command := input("$ "):
            case "exit":
                print("exited")
                break
            case _:
                print(command)


if __name__ == "__main__":
    main()

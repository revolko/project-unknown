from src.command import Command

help_cmd = Command("help", "Shows known commands", [], [], [])


def main():
    while True:
        match command := input("$ "):
            case "exit":
                print("exited")
                break
            case "help":
                print(help_cmd)
            case _:
                print(command)


if __name__ == "__main__":
    main()

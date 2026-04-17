import sqlite3
from src.command import Command

help_cmd = Command("help", "Shows known commands", [], [], [])
db_con = sqlite3.connect("project_unknown.db")
cur = db_con.cursor()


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
    cur.execute(Command.create_table_query())
    cur.execute(help_cmd.insert_query())
    print(cur.execute(Command.list_query()).fetchall())
    main()

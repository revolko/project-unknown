class Command:
    TABLE_NAME = "command"

    def __init__(
        self,
        name: str,
        description: str,
        sub_commands: list["Command"],
        options: list[str],  # TODO: support options with arguments
        arguments: list[str],
    ):
        self.name = name
        self.description = description
        self.sub_commands = sub_commands
        self.options = options
        self.arguments = arguments

    def insert_query(self):
        return f"""INSERT INTO {self.TABLE_NAME} VALUES (
            '{self.name}', '{self.description}', NULL, '{self.options}', '{self.arguments}'
        ) ON CONFLICT DO NOTHING"""

    def __str__(self):
        usage = f"Usage: {self.name}"
        if self.sub_commands:
            usage += " [COMMAND]"
        if self.options:
            usage += " [OPTION]..."
        if self.arguments:
            usage += " [ARGUMENT]..."

        options = "Options:\n" + "\n".join(f"--{option}" for option in self.options)
        arguments = "Arguments:\n" + "\n".join(argument for argument in self.arguments)

        return f"{usage}\n{self.description}\n{options}\n{arguments}"

    @staticmethod
    def create_table_query():
        return f"""CREATE TABLE IF NOT EXISTS {Command.TABLE_NAME}(name TEXT PRIMARY KEY,
        description TEXT,
        parent TEXT REFERENCES {Command.TABLE_NAME} (name) NULL,
        options TEXT,
        arguments TEXT)"""

    @staticmethod
    def list_query():
        return f"SELECT * FROM {Command.TABLE_NAME}"

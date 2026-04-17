class Command:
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

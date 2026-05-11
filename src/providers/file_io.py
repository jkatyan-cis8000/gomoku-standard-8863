import json


class FileIO:
    @staticmethod
    def read_string(path: str) -> str:
        with open(path, "r") as f:
            return f.read()

    @staticmethod
    def write_string(path: str, content: str) -> None:
        with open(path, "w") as f:
            f.write(content)

    @staticmethod
    def read_json(path: str) -> dict:
        content = FileIO.read_string(path)
        return json.loads(content)

    @staticmethod
    def write_json(path: str, data: dict) -> None:
        content = json.dumps(data, indent=2)
        FileIO.write_string(path, content)

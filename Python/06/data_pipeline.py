from abc import ABC, abstractmethod
from typing import Any, Protocol


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None: ...


def csv_field(value: str) -> str:
    if "," in value or '"' in value or "\n" in value:
        return '"' + value.replace('"', '""') + '"'
    return value


def json_text(value: str) -> str:
    value = value.replace("\\", "\\\\")
    value = value.replace('"', '\\"')
    return value.replace("\n", "\\n")


class CSVExportPlugin:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        fields = [csv_field(value) for _, value in data]
        print("CSV Output: ")
        print(",".join(fields))


class JSONExportPlugin:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs = [f'"item_{rank}": "{json_text(value)}"'
                 for rank, value in data]
        print("JSON Output:")
        print("{" + ", ".join(pairs) + "}")


class DataProcessor(ABC):

    def __init__(self, name: str) -> None:
        self.name: str = name
        self._items: list[tuple[int, str]] = []
        self._rank = 0

    def _store(self, item: str) -> None:
        self._items.append((self._rank, item))
        self._rank += 1

    def total_processed(self) -> int:
        return self._rank

    def remaining(self) -> int:
        return len(self._items)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self._items) == 0:
            raise IndexError(f"{self.name} has no data left.")
        return self._items.pop(0)


class DataStream:

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def _find_processor(self, element: Any) -> DataProcessor | None:
        for proc in self._processors:
            if proc.validate(element):
                return proc
        return None

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            proc = self._find_processor(element)
            if proc is None:
                print(
                    "DataStream error - "
                    f"Can't process element in stream: {element}"
                )
                continue
            try:
                proc.ingest(element)
            except (TypeError, ValueError) as e:
                print(f"DataStream error - {proc.name}: {e}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self._processors) == 0:
            print("No processors found, no data")
            return
        for proc in self._processors:
            print(
                f"{proc.name}:"
                f" total {proc.total_processed()} items processed, "
                f"remainig {proc.remaining()} on processor"
            )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            data: list[tuple[int, str]] = []
            while len(data) < nb and proc.remaining() > 0:
                data.append(proc.output())
            if len(data) > 0:
                plugin.process_output(data)


def is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_log(value: Any) -> bool:
    if not isinstance(value, dict) or len(value) == 0:
        return False
    for key, item in value.items():
        if not isinstance(key, str) or not isinstance(item, str):
            return False
    return True


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if is_number(data):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(is_number(item) for item in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise TypeError("Improper numeric data")
        if isinstance(data, list):
            for number in data:
                self._store(str(number))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise TypeError("Improper text data")
        if isinstance(data, list):
            for text in data:
                self._store(text)
        else:
            self._store(data)


class LogProcessor(DataProcessor):
    """docstring for LogProcessor."""

    def __init__(self) -> None:
        super().__init__("Log Processor")

    def validate(self, data: Any) -> bool:
        if is_log(data):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(is_log(item) for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise TypeError("Improper log data")
        if isinstance(data, list):
            for entry in data:
                self._store(": ".join(entry.values()))
        else:
            self._store(": ".join(data.values()))


def extract(processor: DataProcessor, count: int, label: str) -> None:
    plural = "s" if count > 1 else ""
    print(f"Extracting {count} value{plural}")
    for _ in range(count):
        if processor.remaining() == 0:
            print(" Nothing left to extract")
            return
        rank, value = processor.output()
        print(f" {label} {rank}: {value}")


def consume(proc: DataProcessor, count: int) -> None:
    for _ in range(count):
        if proc.remaining() == 0:
            return
        proc.output()


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()
    print()

    print("Registering Numeric Processor")
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(log)
    print()

    first_batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO",
             "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]

    print(f"Send first batch of data on stream: {first_batch}")
    stream.process_stream(first_batch)
    print()
    stream.print_processors_stats()
    print()

    print("Send 3 processed data from each processor to a CSV Plugin")
    stream.output_pipeline(3, CSVExportPlugin())
    print()
    stream.print_processors_stats()
    print()

    second_batch: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR",
             "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"Send another batch of data: {second_batch}")
    stream.process_stream(second_batch)
    print()
    stream.print_processors_stats()

    print("Send 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()

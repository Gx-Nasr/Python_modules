from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        pass


class NumericProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print("Initializing Numeric Processor...")
        print(f"Processing data: {data}")

        print("Validation: ", end="")

        if self.validate(data):
            print("Numeric data verified")
            d_cnt = len(data)
            sum_d = sum(data)
            avg = sum_d / d_cnt
            return f"Processed {d_cnt} numeric values, sum={sum_d}, avg={avg}"
        else:
            print("Data are not numeric")
            return "Data are not numeric"

    def validate(self, data: Any) -> bool:
        try:
            for n in data:
                int(n)
            return True
        except ValueError:
            return False

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class LogProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print("Initializing Log Processor...")
        print(f'Processing data: "{data}"')
        print("Validation: ", end="")
        list_data = data.split(":")
        if self.validate(list_data):
            print("Log entry verified")
            if list_data[0] == "ERROR":
                return f"[ALERT] {list_data[0]} level detected:{list_data[1]}"
            elif list_data[0] == "INFO":
                return f"[INFO] {list_data[0]} level detected:{list_data[1]}"
        else:
            print("The data is incomplete")
            return "The data is incomplete."

    def validate(self, data: Any) -> bool:
        try:
            data[1]
        except IndexError:
            return False

        if data[0] == "ERROR":
            return True
        elif data[0] == "INFO":
            return True
        else:
            return False

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class TextProcessor(DataProcessor):
    def process(self, data: Any) -> str:
        print("Initializing Text Processor...")
        print(f'Processing data: "{data}"')

        print("Validation: ", end="")
        if self.validate(data):
            print("Text data verified")
            str_len = len(data)
            count_word = len(data.split(" "))
            return f"Processed text: {str_len} characters, {count_word} words"
        else:
            print("Data are note text")

    def validate(self, data: Any) -> bool:
        try:
            data + "test"
            return True
        except ValueError:
            return False

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


def ft_num_data(list: list) -> str:
    i = 0
    sum = 0
    for n in list:
        sum += n
        i += 1

    return f"Processed {i} numeric values, sum={sum}, avg={sum/i}"


def ft_txt_data(string: str) -> str:
    data_len = len(string)
    w_count = string.split(" ")
    w_count = len(w_count)
    return f"Processed text: {data_len} characters, {w_count} words"


if __name__ == "__main__":
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    all_data = [
        [1, 2, 3, 4, 5],
        "Hello Nexus World",
        "ERROR: Connection timeout"
    ]
    num_data = NumericProcessor()
    proc_data = num_data.process(all_data[0])
    print(num_data.format_output(proc_data))
    print()

    text_data = TextProcessor()
    proc_text = text_data.process(all_data[1])
    print(text_data.format_output(proc_text))
    print()

    Log_proc = LogProcessor()
    log_text = Log_proc.process(all_data[2])
    print(Log_proc.format_output(log_text))
    print()

    print("=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    print(f"Result 1: {ft_num_data(all_data[0])}")
    print(f"Result 2: {ft_txt_data(all_data[1])}")
    print(f"Result 3: {log_text}")

    print()
    print("Foundation systems online. Nexus ready for advanced streams.")

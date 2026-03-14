from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):
    def __init__(
        self, stream_id: str, stream_type: str, stream_name: str
                 ) -> None:
        self.stream_id = stream_id
        self.stream_type = stream_type
        self.stream_name = stream_name
        self.processed_count = 0
        print(f"Initializing {self.stream_name} Stream...")
        print(f"Stream ID: {self.stream_id}, Type: {self.stream_type}")

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(
        self, data_batch: List[Any], criteria: Optional[str] = None
    ) -> List[Any]:

        print(f"Processing {criteria} batch: [{data_batch[0]}]")
        d_list = [item.split(", ") for item in data_batch]
        return d_list

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        ret_dic = {
            "name": self.stream_name,
            "p_count": self.processed_count
        }
        return ret_dic


class SensorStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id, "Environmental Data", "Sensor")
        self.sensor_alerts = 0

    def process_batch(self, data_batch: List[Any]) -> str:
        d_list = self.filter_data(data_batch, "sensor")
        temp_count = 0
        i = 0
        for item in d_list:
            if item["temp"] >= 25:
                self.sensor_alerts += 1
            temp_count += item["temp"]
            i += 1
            self.processed_count += 1
        avg = temp_count / i
        return f"{self.processed_count} readings processed, avg temp: {avg}°C"

    def filter_data(
            self, data_batch: List[Any], criteria: Optional[str] = None
                    ) -> List[Any]:

        d_list = super().filter_data(data_batch, criteria)
        i = 0
        ls = []
        s_l = []
        for item in d_list:
            ls += [{}]
            for string1 in item:
                s_l = string1.split(":")
                ls[i][s_l[0]] = float(s_l[1]) if "." in s_l[1] else int(s_l[1])
            i += 1

        return ls

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        ret_dic = super().get_stats()
        ret_dic["type_data"] = "readings"
        return ret_dic


class TransactionStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        self.large_trans = 0
        super().__init__(stream_id, "Financial Data", "Transaction")

    def process_batch(self, data_batch: List[Any]) -> str:
        d_list = self.filter_data(data_batch, "transaction")
        s = "+"
        untis = d_list[0]["buy"] - d_list[0]["sell"]
        if untis < 0:
            s = ""
        return f"{self.processed_count} operations, net flow: {s}{untis} units"

    def filter_data(
            self, data_batch: List[Any], criteria: Optional[str] = None
                    ) -> List[Any]:
        d_list = super().filter_data(data_batch, criteria)
        list1 = [{"buy": 0, "sell": 0}]
        string1 = []
        for tmp_list in d_list:
            for n in tmp_list:
                self.processed_count += 1
                string1 = n.split(":")
                if string1[0] == "buy":
                    list1[0]["buy"] += int(string1[1])
                    if list1[0]["buy"] > 100:
                        self.large_trans += 1
                elif string1[0] == "sell":
                    if list1[0]["sell"] > 100:
                        self.large_trans += 1
                    list1[0]["sell"] += int(string1[1])
        return list1

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        ret_dic = super().get_stats()
        ret_dic["type_data"] = "operations"
        return ret_dic


class EventStream(DataStream):
    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id, "System Events", "Event")

    def process_batch(self, data_batch: List[Any]) -> str:
        d_list = super().filter_data(data_batch, "event")
        error_count = 0
        for tmp_list in d_list:
            for n in tmp_list:
                if n == "error":
                    error_count += 1
                self.processed_count += 1
        return f"{self.processed_count} events, {error_count} error detected"

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        ret_dic = super().get_stats()
        ret_dic["type_data"] = "events"
        return ret_dic


class StreamProcessor():
    def ft_stream_processor(stream_list: list) -> None:
        print("=== Polymorphic Stream Processing ===")
        print("Processing mixed stream types through unified interface...\n")

        print("Batch 1 Results:")
        data_dic = {}
        for item in stream_list:
            data_dic = item.get_stats()
            print(f'- {data_dic["name"]} data: {data_dic["p_count"]} '
                  f'{data_dic["type_data"]} processed')
        print()


if __name__ == "__main__":
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    batch = {
        "sensor": [
            "temp:22.5, humidity:65, pressure:1013",
            "temp:15, humidity:50, pressure:950",
            "temp:30, humidity:85, pressure:1255"
            ],
        "trans": ["buy:100, sell:150, buy:75"],
        "event": ["login, error, logout"]
    }
    sensor_data = batch["sensor"]
    Sensor = SensorStream("SENSOR_001")
    print(f"Sensor analysis: {Sensor.process_batch(sensor_data)}\n")

    transaction_data = batch["trans"]
    Trans = TransactionStream("TRANS_001")
    print(f"Transaction analysis: {Trans.process_batch(transaction_data)}\n")

    event_data = batch["event"]
    Event = EventStream("EVENT_001")
    print(f"Event analysis: {Event.process_batch(event_data)}\n")

    class_list = [Sensor, Trans, Event]
    StreamProcessor.ft_stream_processor(class_list)

    print("Stream filtering active: High-priority data only")
    print(f"Filtered results: {Sensor.sensor_alerts} critical sensor alerts,"
          f" {Trans.large_trans} large transaction\n")
    print("All streams processed successfully. Nexus throughput optimal.")

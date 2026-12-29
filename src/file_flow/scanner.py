from pathlib import Path

from .processor_multiprocessing import MultiprocessProcessor
from .processor_multithreading import MultithreadProcessor
from .processor_sequential import SequentialProcessor


class Scanner:
    def __init__(self, processor):
        self.dir_list = []
        self.file_list = []
        self.processor = processor
        match processor:
            case "Multithreading":
                self.processor = MultithreadProcessor
            case "Multiprocessing":
                self.processor = MultiprocessProcessor
            case "Sequential":
                self.processor = SequentialProcessor

    def scan(self, path: Path):

        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Directory does not exist: {path}")

        if not path.is_dir():
            raise NotADirectoryError(f"Not a directory: {path}")

        self.dir_list = [x for x in path.rglob("*") if x.is_dir()]
        self.file_list = [x for x in path.rglob("*") if x.is_file()]
        processor = self.processor(self.dir_list, self.file_list)

        return processor.process()

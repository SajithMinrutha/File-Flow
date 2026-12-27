from pathlib import Path

from .processor import Processor


class Scanner:
    def __init__(self):
        self.dir_list = []
        self.file_list = []

    def scan(self, path: Path):

        path = Path(path)
        if not path.exists():
            raise FileNotFoundError(f"Directory does not exist: {path}")

        if not path.is_dir():
            raise NotADirectoryError(f"Not a directory: {path}")

        self.dir_list = [x for x in path.rglob("*") if x.is_dir()]
        self.file_list = [x for x in path.rglob("*") if x.is_file()]
        processor = Processor(self.dir_list, self.file_list)

        return processor.process()

import hashlib
from concurrent.futures import ThreadPoolExecutor, as_completed

from .file import File


class MultithreadProcessor:
    def __init__(self, dir_list, file_list, workers=8):
        self.extensions = {".txt", ".py", ".md", ".csv", ".json", ".html", ".xml"}
        self.files = []
        self.file_list = file_list
        self.dir_list = dir_list
        self.workers = workers

    def process(self):
        supported_files = [
            file for file in self.file_list if file.suffix.lower() in self.extensions
        ]
        with ThreadPoolExecutor(max_workers=self.workers) as executor:
            futures = {}
            for file in supported_files:
                future = executor.submit(self.process_file, file)
                futures[future] = file
            for future in as_completed(futures):
                file = futures[future]
                try:
                    result = future.result()
                    self.files.append(result)
                except Exception as error:
                    print(f"Failed to process {file}: {error}")
        return self.files

    @staticmethod
    def content_process(path):
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
            line_count = len(content.splitlines())
            word_count = len(content.split())
            hash_object = hashlib.sha256(content.encode("utf-8"))
            file_hash = hash_object.hexdigest()
            return {
                "line_count": line_count,
                "word_count": word_count,
                "file_hash": file_hash,
            }

    def process_file(self, path):
        name = path.name
        size = path.stat().st_size

        content = self.content_process(path)

        return File(
            file_name=name,
            size=size,
            lines=content["line_count"],
            words=content["word_count"],
            SHA256=content["file_hash"],
        )

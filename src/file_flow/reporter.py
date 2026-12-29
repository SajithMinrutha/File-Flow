class Reporter:
    @staticmethod
    def report(files):
        for file in files:
            print(file.to_dict())

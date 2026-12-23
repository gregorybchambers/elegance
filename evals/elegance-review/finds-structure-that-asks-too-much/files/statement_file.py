import csv


class StatementFile:
    def __init__(self, path):
        self.path = path
        self.handle = None
        self.writer = None
        self.columns = []

    def set_columns(self, columns):
        self.columns = columns

    def open(self):
        # The archive viewer is Excel, which reads UTF-8 correctly only with a byte order mark.
        self.handle = open(self.path, "w", newline="", encoding="utf-8-sig")
        self.writer = csv.DictWriter(self.handle, self.columns)

    def write_header(self):
        self.writer.writeheader()

    def write_rows(self, rows):
        self.writer.writerows(rows)

    def close(self):
        self.handle.close()

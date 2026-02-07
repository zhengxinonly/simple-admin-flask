from flask import request


class Page:
    def __init__(self):
        self.page = request.args.get("page", default=1, type=int)
        self.per_page = request.args.get("size", default=10, type=int)

import uuid


class User:
    def __init__(self):
        self.first_name = "Alex"
        self.last_name = "Tester"
        self.email = f"qa89-{uuid.uuid4().hex[:12]}@example.com"
        self.password = uuid.uuid4().hex

class TokenManager:
    def __init__(self, max_tokens=3):
        self.max_tokens = max_tokens
        self.active_tokens = {}

    def request_token(self, truck_id):
        if len(self.active_tokens) < self.max_tokens:
            self.active_tokens[truck_id] = True
            return True
        return False

    def release_token(self, truck_id):
        if truck_id in self.active_tokens:
            del self.active_tokens[truck_id]

    def has_token(self, truck_id):
        return truck_id in self.active_tokens

    def current_occupancy(self):
        return len(self.active_tokens)
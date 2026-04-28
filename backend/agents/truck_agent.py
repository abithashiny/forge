class TruckAgent:
    def __init__(self, truck_id):
        self.id = truck_id
        self.has_token = False
        self.position = {"x": 0, "y": 0}
        self.target = None

    def update_position(self, x, y):
        self.position["x"] = x
        self.position["y"] = y

    def assign_target(self, target):
        self.target = target

    def decide(self, token_manager, orchestrator):
        if not self.has_token:
            granted = token_manager.request_token(self.id)
            if granted:
                self.has_token = True
            else:
                return "WAIT"

        if self.target is None:
            self.target = orchestrator.assign_dump_point(self.id)

        return "MOVE"
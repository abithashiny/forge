import random

class FleetOrchestrator:
    def __init__(self):
        self.dump_points = []

    def update_dump_points(self, points):
        self.dump_points = points

    def assign_dump_point(self, truck_id):
        if not self.dump_points:
            return None
        
        # simple strategy: nearest/random (upgrade later)
        return random.choice(self.dump_points)
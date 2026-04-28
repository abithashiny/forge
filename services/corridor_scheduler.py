import time

class CorridorScheduler:
    def __init__(self):
        self.reservations = {}

    def request_entry(self, truck_id, corridor_id):
        current_time = time.time()

        if corridor_id not in self.reservations:
            self.reservations[corridor_id] = {
                "truck_id": truck_id,
                "expiry": current_time + 5
            }
            return True

        # check if expired
        if self.reservations[corridor_id]["expiry"] < current_time:
            self.reservations[corridor_id] = {
                "truck_id": truck_id,
                "expiry": current_time + 5
            }
            return True

        return False

    def release(self, corridor_id):
        if corridor_id in self.reservations:
            del self.reservations[corridor_id]
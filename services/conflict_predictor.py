import math

class ConflictPredictor:
    def __init__(self, safety_distance=5):
        self.safety_distance = safety_distance

    def check_conflict(self, truck_a, truck_b):
        dx = truck_a["x"] - truck_b["x"]
        dy = truck_a["y"] - truck_b["y"]

        distance = math.sqrt(dx*dx + dy*dy)

        if distance < self.safety_distance:
            return True
        
        return False

    def detect_all_conflicts(self, trucks):
        conflicts = []

        for i in range(len(trucks)):
            for j in range(i+1, len(trucks)):
                if self.check_conflict(trucks[i], trucks[j]):
                    conflicts.append((trucks[i]["id"], trucks[j]["id"]))

        return conflicts
    
    def assign_priorities(self, conflicts):
        priority_map = {}

        for t1, t2 in conflicts:
            if t1 < t2:
                priority_map[t1] = "MOVE"
                priority_map[t2] = "STOP"
            else:
                priority_map[t2] = "MOVE"
                priority_map[t1] = "STOP"

        return priority_map
    
    def assign_smart_actions(self, trucks):
        actions = {t["id"]: "MOVE" for t in trucks}

        for i in range(len(trucks)):
            for j in range(i + 1, len(trucks)):
                t1 = trucks[i]
                t2 = trucks[j]

                dx = t1["x"] - t2["x"]
                dy = t1["y"] - t2["y"]
                distance = (dx**2 + dy**2) ** 0.5

                if distance < self.safety_distance:
                    # critical zone
                    if distance < self.safety_distance / 2:
                        if t1["id"] < t2["id"]:
                            actions[t2["id"]] = "STOP"
                        else:
                            actions[t1["id"]] = "STOP"
                    else:
                        # moderate conflict → slow
                        if t1["id"] < t2["id"]:
                            actions[t2["id"]] = "SLOW"
                        else:
                            actions[t1["id"]] = "SLOW"

        return actions
    
    def assign_smart_actions(self, trucks):
        actions = {t["id"]: "MOVE" for t in trucks}

        for i in range(len(trucks)):
            for j in range(i + 1, len(trucks)):
                t1 = trucks[i]
                t2 = trucks[j]

                dx = t1["x"] - t2["x"]
                dy = t1["y"] - t2["y"]
                distance = (dx**2 + dy**2) ** 0.5

                if distance < self.safety_distance:
                    # critical zone
                    if distance < self.safety_distance / 2:
                        if t1["id"] < t2["id"]:
                            actions[t2["id"]] = "STOP"
                        else:
                            actions[t1["id"]] = "STOP"
                    else:
                        # moderate conflict → slow
                        if t1["id"] < t2["id"]:
                            actions[t2["id"]] = "SLOW"
                        else:
                            actions[t1["id"]] = "SLOW"

        return actions
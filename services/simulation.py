import random

class Simulation:
    def __init__(self, token_manager, orchestrator, conflict_predictor):
        self.token_manager = token_manager
        self.orchestrator = orchestrator
        self.conflict_predictor = conflict_predictor

        self.trucks = []

    def init_trucks(self, n=4):
        self.trucks = [
            {"id": "T1", "x": 5, "y": 5, "has_token": False, "target": None},
            {"id": "T2", "x": 6, "y": 5, "has_token": False, "target": None},
            {"id": "T3", "x": 15, "y": 15, "has_token": False, "target": None},
            {"id": "T4", "x": 18, "y": 18, "has_token": False, "target": None},
        ]

    def step(self):
        for t in self.trucks:
            if not t["has_token"]:
                granted = self.token_manager.request_token(t["id"])
                t["has_token"] = granted

            if t["target"] is None:
                t["target"] = {"x": random.randint(0, 20), "y": random.randint(0, 20)}

        conflicts = self.conflict_predictor.detect_all_conflicts(self.trucks)

        # NEW smart actions
        actions = self.conflict_predictor.assign_smart_actions(self.trucks)

        for t in self.trucks:
            decision = actions.get(t["id"], "MOVE")

            if decision == "STOP":
                continue

            step_size = 1
            if decision == "SLOW":
                step_size = 0.5

            if t["target"]:
                dx = t["target"]["x"] - t["x"]
                dy = t["target"]["y"] - t["y"]

                if abs(dx) > 0:
                    t["x"] += step_size if dx > 0 else -step_size
                if abs(dy) > 0:
                    t["y"] += step_size if dy > 0 else -step_size

        return {
            "trucks": self.trucks,
            "conflicts": conflicts,
            "actions": actions
        }
    
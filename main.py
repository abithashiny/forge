from fastapi import FastAPI
from services.token_manager import TokenManager
from services.orchestrator import FleetOrchestrator
from services.conflict_predictor import ConflictPredictor
from services.simulation import Simulation

app = FastAPI()

token_manager = TokenManager(max_tokens=2)
orchestrator = FleetOrchestrator()
conflict_predictor = ConflictPredictor()

simulation = Simulation(token_manager, orchestrator, conflict_predictor)
simulation.init_trucks(4)


@app.get("/step")
def step():
    return simulation.step()
from app.calculator import divide
from app.logger import log_event

def simulate_production():
    try:
        result = divide(10, 0)  # simulate runtime failure
        log_event(f"Success: {result}")
    except Exception as e:
        log_event(f"ERROR: {str(e)}")

if __name__ == "__main__":
    simulate_production()

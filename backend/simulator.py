import random

def generate_machine(machine_id):
    return {
        "machine_id": machine_id,
        "temperature": round(random.uniform(60, 95), 2),
        "vibration": round(random.uniform(0.2, 1.8), 2),
        "power": round(random.uniform(500, 2000), 2),
        "runtime_hours": random.randint(100, 5000)
    }

def get_all_machines():
    return [
        generate_machine(f"M-{i:02d}")
        for i in range(1, 11)
    ]
import random


def generate_telemetry():

    temperature = round(random.uniform(800, 1000), 1)
    pressure = round(random.uniform(110, 150), 1)
    fuel_flow = round(random.uniform(40, 60), 1)
    oxidizer_flow = round(random.uniform(60, 100), 1)
    vibration = round(random.uniform(2, 8), 1)

    return temperature, pressure, fuel_flow, oxidizer_flow, vibration


# Retrieve measurements
temperature, pressure, fuel_flow, oxidizer_flow, vibration = generate_telemetry()


# Store measurements
sensors = [
{"name": "Temperature", "value": temperature, "limit": 900},
{"name": "Pressure", "value": pressure, "limit": 130},
{"name": "Fuel flow", "value": fuel_flow, "limit": 50},
{"name": "Oxidizer flow", "value": oxidizer_flow, "limit": 80},
{"name": "Turbopump vibration", "value": vibration, "limit": 5}
]


# Check measurements
def check_sensor(sensor_name, value, limit):

    print(f"{sensor_name}: {value}")

    if value > limit:
        print("WARNING: Above reference limit!")
    else:
        print("Status: Within reference range.")

    print("-------------------------")


# Monitor sensors
for sensor in sensors:
    check_sensor(
        sensor["name"],
        sensor["value"],
        sensor["limit"]
)

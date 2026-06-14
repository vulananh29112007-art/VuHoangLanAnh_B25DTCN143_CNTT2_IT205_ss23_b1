from datetime import datetime, timedelta

def predict_eta(departure_str, distance_km, speed=60) :
    start = datetime.strptime(departure_str,"%Y-%m-%d %H:%M:%S")
    return start + timedelta(hours=distance_km/speed)
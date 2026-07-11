def calculate_status(score):
    if score > 90:
        return "excellent"
    elif score > 70:
        return "good"
    else:
        return "regular"


def read_secret_file():
    return "credential managed by environment configuration"
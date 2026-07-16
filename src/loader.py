from scipy.io import loadmat
import pandas as pd


def load_battery(path: str):
    """
    Carrega um arquivo .mat da NASA.
    """
    return loadmat(path)


def get_cycles(battery_dict: dict, battery_name: str):
    """
    Retorna todos os ciclos da bateria.
    """
    return battery_dict[battery_name]["cycle"][0, 0]


def summarize_cycles(cycles):
    """
    Cria um DataFrame resumindo todos os ciclos.
    """
    records = []

    for i in range(cycles.shape[1]):
        cycle = cycles[0, i]

        cycle_type = str(cycle["type"][0])

        ambient_temp = float(cycle["ambient_temperature"][0][0])

        records.append({
            "cycle_number": i + 1,
            "type": cycle_type,
            "ambient_temperature": ambient_temp
        })

    return pd.DataFrame(records)


def get_discharge_capacity(cycles):
    """
    Extrai a capacidade de todos os ciclos de descarga.
    """
    records = []

    for i in range(cycles.shape[1]):

        cycle = cycles[0, i]

        cycle_type = str(cycle["type"][0])

        if cycle_type != "discharge":
            continue

        data = cycle["data"][0, 0]

        if "Capacity" not in data.dtype.names:
            continue

        capacity = float(data["Capacity"].squeeze())

        records.append({
            "cycle": i + 1,
            "capacity": capacity
        })

    return pd.DataFrame(records)
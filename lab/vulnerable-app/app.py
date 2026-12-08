"""App mínima del laboratorio.

Detalle importante para el caso de VEX (docs/05): la app solo usa yaml.safe_load().
CVE-2020-14343 (PyYAML < 5.4) afecta a full_load()/FullLoader, por lo que el código
vulnerable no está en la ruta de ejecución → candidato a OpenVEX "not_affected".
"""
import time

import yaml

CONFIG = """
service: lab
port: 8080
"""


def load_config(raw: str) -> dict:
    # safe_load: nunca construye objetos Python arbitrarios
    return yaml.safe_load(raw)


if __name__ == "__main__":
    cfg = load_config(CONFIG)
    print(f"[lab] {cfg['service']} arrancado en :{cfg['port']}")
    while True:
        time.sleep(3600)

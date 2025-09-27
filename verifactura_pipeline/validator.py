
from typing import Dict, Any
from math import isclose

def validate_totals(data: Dict[str, Any], eps: float = 1.0) -> Dict[str, Any]:
    sub, iva, desc, total = data.get("SUBTOTAL"), data.get("IVA"), data.get("DESCUENTO") or 0.0, data.get("TOTAL")
    ok = None
    if sub is not None and iva is not None and total is not None:
        ok = isclose(sub + iva - (desc or 0.0), total, rel_tol=0, abs_tol=eps)
    return {"totales_ok": ok}

def add_confidence(data: Dict[str, Any]) -> Dict[str, float]:
    conf = {}
    strong = ["VIN_CHASIS","RUC","NUMERO_FACTURA","FECHA_DOCUMENTO","TOTAL","SUBTOTAL","IVA"]
    for k,v in data.items():
        if v is None: conf[k] = 0.0
        elif k in strong: conf[k] = 0.95
        else: conf[k] = 0.7
    return conf

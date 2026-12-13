import json
import os
from datetime import datetime, timezone

def generate_forensic_report(reports_dir: str, incident_data: dict) -> str:
    os.makedirs(reports_dir, exist_ok=True)
    
    # Gera um carimbo de data/hora universal (UTC) - padrão obrigatório em SOC
    now_utc = datetime.now(timezone.utc)
    incident_id = f"INC-{now_utc.strftime('%Y%m%d_%H%M%S')}"
    file_path = os.path.join(reports_dir, f"{incident_id}.json")

    report = {
        "incident_id": incident_id,
        "generated_at_utc": now_utc.isoformat(),
        **incident_data
    }

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)

    return file_path

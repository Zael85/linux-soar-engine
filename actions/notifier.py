import json
import urllib.request

def send_discord_alert(webhook_url: str, incident: dict) -> bool:
    if not webhook_url or not webhook_url.startswith("http"):
        return False

    # Vermelho (15158332) para CRÍTICO, Laranja (16753920) para ALTO
    color = 15158332 if incident["severity"] == "CRITICAL" else 16753920

    payload = {
        "username": "Linux SOAR Engine",
        "embeds": [{
            "title": f"🚨 Incidente {incident['severity']}: {incident['title']}",
            "description": incident["description"],
            "color": color,
            "fields": [
                {"name": "IP Atacante", "value": incident["source_ip"], "inline": True},
                {"name": "Status Firewall", "value": incident["firewall_result"]["status"], "inline": True},
                {"name": "Prova Forense", "value": incident["report_file"], "inline": False}
            ]
        }]
    }

    req = urllib.request.Request(
        webhook_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "Linux-SOAR/1.0"}
    )

    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            return response.status in (200, 204)
    except Exception:
        return False

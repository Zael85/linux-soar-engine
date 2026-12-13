import json
import os
from datetime import datetime, timezone

# Importando os módulos que nós mesmos criamos na pasta actions
from actions.firewall import block_ip
from actions.forensics import generate_forensic_report
from actions.notifier import send_discord_alert

def load_json_safe(path: str) -> list:
    """Lê arquivos JSON com segurança, evitando que o programa quebre se o arquivo não existir."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            return data if isinstance(data, list) else [data]
        except json.JSONDecodeError:
            return []

def run_engine():
    print("🛡️  Iniciando Linux SOAR Engine...")
    
    with open("config.json", "r", encoding="utf-8") as f:
        config = json.load(f)

    # 1. Ingestão de dados (Lê os alertas dos outros 2 projetos)
    ssh_alerts = load_json_safe(config["ssh_log_path"])
    fim_alerts = load_json_safe(config["fim_log_path"])

    print(f"[*] Alertas lidos -> SSH: {len(ssh_alerts)} | Integridade (FIM): {len(fim_alerts)}")

    if not ssh_alerts:
        print("[✓] Nenhum ataque SSH pendente. Sistema seguro.")
        return

    # 2. Análise e Correlação
    for event in ssh_alerts:
        attacker_ip = event.get("ip") or event.get("source_ip")
        if not attacker_ip:
            continue

        # Se houve ataque SSH E alteração de arquivo crítico, o nível sobe para CRÍTICO!
        is_compromised = len(fim_alerts) > 0
        severity = "CRITICAL" if is_compromised else "HIGH"
        title = (
            "Invasão Detectada: Brute Force SSH + Alteração de Arquivo!"
            if is_compromised
            else "Ataque de Força Bruta SSH Bloqueado"
        )

        # 3. Execução da Resposta Automatizada (Playbook)
        fw_result = block_ip(attacker_ip, dry_run=config["dry_run"])

        incident = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "severity": severity,
            "title": title,
            "description": "Contenção automatizada executada pelo motor SOAR.",
            "source_ip": attacker_ip,
            "ssh_evidence": event,
            "fim_evidence": fim_alerts if is_compromised else [],
            "firewall_result": fw_result
        }

        report_path = generate_forensic_report(config["reports_dir"], incident)
        incident["report_file"] = report_path

        discord_sent = send_discord_alert(config["discord_webhook_url"], incident)

        print(f"\n[!] INCIDENTE PROCESSADO ({severity})")
        print(f"    -> IP Alvo: {attacker_ip}")
        print(f"    -> Firewall: {fw_result['message']}")
        print(f"    -> Relatório Forense: {report_path}")
        print(f"    -> Alerta Discord: {'Enviado' if discord_sent else 'Não configurado'}")

if __name__ == "__main__":
    run_engine()

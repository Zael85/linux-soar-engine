import subprocess

def block_ip(ip_address: str, dry_run: bool = True) -> dict:
    # Proteção de segurança: nunca bloquear o próprio computador
    if not ip_address or ip_address in ["127.0.0.1", "localhost", "::1"]:
        return {"status": "ignored", "reason": "IP local protegido contra autobloqueio"}

    # Comando do firewall UFW no Linux
    command = ["sudo", "ufw", "deny", "from", ip_address, "to", "any"]

    if dry_run:
        return {
            "status": "simulated",
            "command": " ".join(command),
            "message": f"[SIMULAÇÃO] IP {ip_address} seria bloqueado no firewall UFW."
        }

    try:
        subprocess.run(command, check=True, capture_output=True, text=True)
        return {
            "status": "blocked",
            "command": " ".join(command),
            "message": f"IP {ip_address} bloqueado com sucesso via UFW."
        }
    except subprocess.CalledProcessError as e:
        return {"status": "error", "error": e.stderr.strip()}

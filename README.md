# 🛡️ Linux SOAR Engine
![Release](https://img.shields.io/badge/release-v1.0.0-brightgreen) ![Python](https://img.shields.io/badge/python-3.8+-blue) ![License](https://img.shields.io/badge/license-MIT-green)

Motor de **SOAR (Security Orchestration, Automation and Response)** desenvolvido em Python puro para correlacionar eventos de segurança, conter ataques automaticamente no firewall Linux (`UFW`), gerar evidências forenses em JSON e disparar alertas em tempo real.

Este projeto atua como o cérebro central de resposta automatizada conectando meus dois monitores de segurança:
* **[SSH Bruteforce Detector](https://github.com/Zael85/ssh-bruteforce-detector)** (Detecção de força bruta em logs de autenticação)
* **[Linux File Integrity Monitor](https://github.com/Zael85/linux-integrity-monitor)** (Detecção de alterações não autorizadas via SHA-256)

---

## 📸 Demonstração em Execução

![Demonstração do Linux SOAR Engine](assets/demo-soar.png)

---

## ⚙️ Arquitetura e Fluxo de Resposta

```text
[Logs SSH] ──┐
             ├──▶ [ engine.py (Correlação) ] ──┬──▶ [ actions/firewall.py ]  (Bloqueio UFW)
[Logs FIM] ──┘                                 ├──▶ [ actions/forensics.py ] (Relatório JSON UTC)
                                               └──▶ [ actions/notifier.py ]  (Alerta Discord)
```

### Níveis de Severidade e Playbooks
* **HIGH (Brute Force SSH isolado):** Bloqueia o IP atacante no `UFW`, gera relatório forense e notifica a equipe.
* **CRITICAL (Brute Force SSH + Alteração de Integridade):** Correlaciona a tentativa de invasão com modificação de arquivos críticos do sistema, acionando resposta prioritária.

---

## 🚀 Como Executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Zael85/linux-soar-engine.git
   cd linux-soar-engine
   ```

2. **Execute o motor (já inclui arquivos de simulação `test_ssh.json` e `test_fim.json`):**
   ```bash
   python3 engine.py
   ```

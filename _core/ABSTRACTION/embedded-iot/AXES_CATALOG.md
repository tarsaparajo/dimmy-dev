# ABSTRACTION/embedded-iot/AXES_CATALOG — Eixos de Abstracao para Embedded / IoT

**Tipo:** Documento canonico — eixos especificos para embedded / firmware / IoT.
**Companheiro:** `_core/ABSTRACTION/embedded-iot/TAXONOMY.md`.

---

## Filosofia

Embedded tem eixos derivados de constraints de hardware: memoria limitada, energia limitada, tempo real, communication intermitente, regulatory compliance.

---

## Refinamentos dos 18 eixos genericos sob lente embedded

### Eixo 1 — Provider Abstraction em embedded

Provider = HAL vendor + RTOS choice + cloud platform. Trocar HAL = portabilidade trabalhosa.

### Eixo 2 — Environment Abstraction em embedded

Build configurations: debug (com logs + RTT) vs release (otimizado size + sem debug). Hardware variants (rev A, B, C). Production vs Dev fleet.

### Eixo 4 — Feature Abstraction em embedded

Feature flags via Device Shadow / Twin no cloud. Device consume + apply. Sem cloud = config local imutavel.

### Eixo 10 — Resource Abstraction em embedded

Recursos CRITICOS: RAM (KB), Flash (MB), CPU (MHz), Energy (mAh), Radio bandwidth (kbps), Time (real-time deadlines).

### Eixo 12 — Identity Abstraction em embedded

Device identity em secure element OR fuse-burned ID. X.509 cert provisioned em factory.

### Eixo 14 — Execution Abstraction em embedded

ISRs (interrupt context) vs Tasks (RTOS) vs Bottom Halves vs Background loop. Cooperative vs preemptive RTOS.

### Eixo 17 — Event Abstraction em embedded

Hardware events (GPIO change, timer expire) → ISR → semaphore → task. Software events via message queue.

### Eixo 18 — State Abstraction em embedded

State persistido em flash OR FRAM OR EEPROM. State machine explicita para device lifecycle.

---

## Eixos novos especificos de embedded

### Eixo emb-1 — Power Profile Strategy — "como minimizar consumo"

Always-on (cabo USB), duty-cycled (battery), event-driven (sleep ate interrupt), energy harvesting (solar / kinetic).

### Eixo emb-2 — Communication Protocol Strategy — "como dispositivo conecta"

WiFi, BLE, Zigbee, Thread, Matter, LoRaWAN, NB-IoT, LTE-M, Cat-M, sub-GHz proprietario, wired (Modbus, CAN, Ethernet).

### Eixo emb-3 — OTA Strategy — "como push firmware update"

A/B partition (safest, doubles flash), single + recovery, delta updates, secure boot validation.

### Eixo emb-4 — RTOS Strategy — "qual scheduler"

FreeRTOS, Zephyr, ThreadX, Mbed OS, ChibiOS, NuttX, bare-metal (sem RTOS), Linux embarcado.

### Eixo emb-5 — Crypto Storage Strategy — "onde chaves vivem"

Software-only (vulneravel), Secure Element (ATECC, SE050, OPTIGA), TPM, MCU built-in TrustZone, HSM externo.

### Eixo emb-6 — Provisioning / Commissioning Strategy — "como device entra na rede"

Factory provisioned (cert + creds em hardware), QR code + phone app, BLE commissioning, Matter onboarding, manual config via serial.

### Eixo emb-7 — Telemetry / Data Backhaul Strategy — "como dados chegam ao cloud"

Direct device → cloud (cellular), via gateway (BLE/Zigbee → gateway → WiFi → cloud), edge processing + summary uplink.

### Eixo emb-8 — Compliance / Certification Strategy

Quais certificacoes (FCC, CE, Anatel, FDA, ISO 13485, ISO 26262, IEC 62443, IEC 62304). Cada um tem custo + tempo + governance.

### Eixo emb-9 — Lifetime / Lifecycle Strategy

Product lifetime declarado (5, 10, 15 anos). EOL policy. Long-term security support. Component availability.

### Eixo emb-10 — Safety-Critical vs Best-Effort

Soft real-time (perda de deadline = degraded UX) vs hard real-time (perda = falha sistemica). Certificavel safety standard.

### Eixo emb-11 — Edge vs Cloud Processing — "onde decisao acontece"

Decisao no device (low latency, autonomia), no edge gateway (intermediate), no cloud (full compute). Hibridos.

---

## Cross-platform consistency

| Eixo embedded | Regra ↔ outras superficies |
|---------------|----------------------------|
| Cloud backend | MQTT/CoAP/HTTP uplink. Device Shadow consistency. |
| Mobile companion | BLE pairing + provisioning. Phone como UI. |
| OTA | Cloud campaign manager + device acknowledge. |
| Auth | X.509 cert mutual TLS preferido. |

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 8 refinamentos + 11 eixos especificos embedded. |

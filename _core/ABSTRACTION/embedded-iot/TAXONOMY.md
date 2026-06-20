# ABSTRACTION/embedded-iot/TAXONOMY — Refinamentos de Abstracao para Embedded / IoT

**Tipo:** Documento canonico — taxonomia de abstracao especifica para firmware embarcado e dispositivos IoT.
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie embedded / IoT / firmware.
**Companheiro:** `_core/ABSTRACTION/embedded-iot/AXES_CATALOG.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/TAXONOMY.md`.

---

## Filosofia

Embedded / IoT e plataforma com **constraints fundamentalmente diferentes** de software de aplicacao:

1. **Recursos severamente limitados.** RAM em KB (nao GB), flash em MB, CPU em MHz (nao GHz), sem GPU, sem network sempre disponivel. Software tem que caber em footprint apertado.
2. **Tempo real e seguranca funcional.** Sistemas onde delay = falha de seguranca (medical, automotive, industrial). RTOS (FreeRTOS, Zephyr, ThreadX) em vez de Linux. Determinismo de latencia obrigatorio.
3. **Hardware-software interplay obrigatorio.** Sem abstracao "software puro" — sempre tocando hardware (GPIO, I2C, SPI, UART, CAN, ADC, DAC, timers, watchdog). HAL (Hardware Abstraction Layer) e camada primaria.
4. **OTA updates sao operacao critica.** Atualizar dispositivo no campo via OTA (Over-The-Air) e necessidade real, MAS um update bricked = device-recall expensive. Bootloader com fallback (A/B partition) e padrao.
5. **Power management e dimensao primaria.** Battery-operated devices precisam de Deep Sleep + wake-on-interrupt + duty cycling. CPU 95% do tempo dormindo.
6. **Communication protocols variados.** WiFi (alto consumo), Bluetooth LE (baixo, short range), Zigbee, LoRaWAN (long range, low power), NB-IoT, LTE-M, MQTT, CoAP, sub-GHz proprietarios.
7. **Compliance regulatorio.** FCC (US), CE (EU), Anatel (BR), IEC 62443 (industrial), HIPAA + FDA (medical), ISO 26262 (automotive). Cada um tem ciclo de certificacao + custo + governance proprios.

---

## Camadas refinadas (sob lente embedded)

### Provider (Strategy) — embedded

Provider tipicamente = HAL drivers + library de protocolo + cloud service:
- HAL: vendor-provided (STM32 HAL, ESP-IDF, nRF Connect SDK) OR portable (Zephyr drivers, Arduino HAL).
- Communication library: lwIP / FreeRTOS+TCP / NimBLE / OpenThread.
- Cloud connectivity: AWS IoT, Azure IoT Hub, Google Cloud IoT, Particle, Balena.

### Driver / SDK / HTTP Client — embedded

Driver layer e camada **primaria** em embedded. Cada peripheral tem driver. Bus protocol drivers (I2C, SPI, UART). Sensor drivers. Display drivers. Power management drivers.

### External System — embedded

- Sensors (temperatura, umidade, acelerometro, GPS, ambient light, etc.).
- Actuators (motors, LEDs, relays, valves).
- Cloud backend (telemetry uplink + command downlink).
- Other devices (mesh networking, BLE peripherals).
- Mobile companion app (via BLE / WiFi direct).

### Camadas novas (especificas embedded)

#### Camada nova emb-1 — Hardware Abstraction Layer (HAL)

Camada que isola codigo de aplicacao das peculiaridades do MCU/SoC. GPIO, peripherals, clock tree, interrupts.

#### Camada nova emb-2 — RTOS Layer

Tasks, semaphores, mutexes, message queues, software timers. Scheduling preemptivo OR cooperativo. ISRs (Interrupt Service Routines).

#### Camada nova emb-3 — Communication Stack Layer

Physical (radio) -> MAC -> Network (IP / 6LoWPAN) -> Transport (UDP / TCP / DTLS / TLS) -> Application (MQTT / CoAP / HTTP).

#### Camada nova emb-4 — Power Management Layer

Sleep modes (active, idle, sleep, deep sleep, hibernate, off), wake sources (timer, GPIO, peripheral), DVFS (Dynamic Voltage Frequency Scaling).

#### Camada nova emb-5 — OTA Update Layer

Bootloader + image management + signature verification + rollback. A/B partition OR single + recovery.

#### Camada nova emb-6 — Secure Element / Crypto Layer

Hardware-backed crypto (TPM, ATECC, SE050, OPTIGA). Certificate storage. Secure boot.

---

## Padroes de composicao especificos de embedded

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| em1 | **Interrupt Service Routine (ISR)** | Como responder a evento hardware imediatamente? | Timer interrupt fires → ISR signals semaphore → RTOS task processes |
| em2 | **Producer-Consumer (Queue)** | Como passar dados entre ISR e task? | Ring buffer / FreeRTOS Queue. ISR enqueue, task dequeue. |
| em3 | **State Machine (FSM)** | Como organizar fluxo determinista do device? | switch-case OR generated from Plant UML / Stately |
| em4 | **Watchdog + Recovery** | Como recuperar de freeze? | Hardware watchdog reseta MCU se nao for "kicked" em N segundos |
| em5 | **Sensor Fusion** | Como combinar dados de multiplos sensores? | Complementary / Kalman filter para acelerometro + gyro |
| em6 | **A/B Partition Update** | Como OTA com rollback automatico? | Partition A boot, fail → fallback B. Sucesso → mark active. |
| em7 | **Power Profile / Duty Cycle** | Como minimizar consumo? | 1% awake (sense + transmit), 99% deep sleep |
| em8 | **Shadow / Twin (Cloud State)** | Como sync state device ↔ cloud com offline tolerance? | AWS IoT Device Shadow, Azure IoT Twin: cloud desired ↔ device reported state |
| em9 | **Commissioning / Onboarding** | Como device entra na rede pela primeira vez? | BLE provisioning + WiFi credentials, QR code, Matter onboarding |

---

## Painel administrativo — componentes para embedded

> Painel admin de embedded **vive em cloud backend** (device management platform). Device consome via comandos downlink.

| Componente | Manifestacao embedded |
|------------|------------------------|
| Provider Registry | Cloud platform escolhe firmware version OR feature config per device fleet |
| Feature Flags | Device Shadow / Twin com flags |
| Updates | Fleet management OTA campaign |
| Observability | Telemetry uplink + cloud dashboard |
| Cost Controls | Data plan caps (NB-IoT bytes, LoRa messages) |
| Audit Logs | Device events sent uplink |
| Versioning | Firmware version + protocol version reported |
| Sandbox | Test devices em fleet "staging" |
| Health Checks | Heartbeat periodico + offline detection |
| Deprecation | OTA force-update OR end-of-life policy |

---

## Heuristicas especificas de embedded

- **Watchdog nao e opcional.** Software trava. Watchdog hardware reseta. Sem ele, device fica brick em campo.

- **OTA brick = recall.** Devices em campo nao tem botao "rollback manual". Bootloader com A/B partition OR fallback boot e obrigatorio.

- **Memory leak mata em uso longo.** Device roda meses/anos. KB de leak = OOM crash. malloc/free perigoso; static allocation preferida.

- **ISR rapida ou sistema trava.** ISR longa = miss other interrupts. Trabalho real em task; ISR so signal.

- **Power profile depende de **TODA** a stack.** WiFi sempre ON drena 100mA; BLE LE 1mA; LoRa 50mA durante TX, 0.001mA idle. Decisao de protocolo determina battery life.

- **Crypto em software e lento + drena bateria.** Hardware secure element OR coprocessor crypto (RSA, ECC) e dramaticamente melhor.

- **Communication retry com exponential backoff.** Network embedded e instavel. Tight retry = drena bateria; sem retry = falha frequente.

- **Time sync e nao-trivial.** RTC drift. NTP exige network. GPS exige line-of-sight. Decidir granularidade de time (segundo? minuto? hora?) cedo.

- **Certification cycle e parte do roadmap.** FCC test, CE test, Anatel test, etc. Cada um custa dinheiro + tempo. Re-test exige re-certification em alguns mercados.

- **Field debugging e dificil.** Sem ssh, sem console em produto deployed. Logs locais + telemetry uplink + remote debug (J-Link em fabrica, lockdown em campo).

- **Sensor calibration drift no tempo.** Sensores tem zero offset que drifta. Recalibration periodica OR algoritmos de drift compensation.

- **EMC / EMI / ESD.** Compatibility eletromagnetica, interferencia, descarga estatica. Hardware design + firmware coexistem para passar testes.

- **Secure boot impede modding mas tambem impede debug pos-deploy.** Trade-off seguranca vs serviceability.

- **Provisioning seguro e dificil.** Como device fica com credentials de cloud uniquely? Factory provisioning OR commissioning flow com phone app.

---

## Arquetipos de produto embedded

### Arquetipo Emb-A — Consumer IoT (smart home)

**Contexto:** dispositivo conectado para consumidor final (smart bulb, thermostat, smart plug, doorbell).

**Combinacao base:**
- ESP32 / Realtek / Nordic nRF.
- WiFi OR Zigbee OR Matter.
- Cloud platform (AWS IoT, Particle, vendor proprietario).
- Mobile companion app.
- OTA via cloud fleet management.

### Arquetipo Emb-B — Industrial IoT

**Contexto:** sensoriamento industrial / SCADA / monitoring (fabricas, agricultura, infraestrutura).

**Combinacao base:**
- STM32 / ARM Cortex-M com RTOS.
- Modbus / OPC-UA / MQTT.
- Edge gateway + cloud backend.
- IEC 62443 compliance.
- 5-10 anos lifetime.

### Arquetipo Emb-C — Medical Device

**Contexto:** dispositivo medico (continuous glucose monitor, fitness tracker FDA-cleared, hospital equipment).

**Combinacao base:**
- ARM Cortex-M com RTOS certificavel (FreeRTOS+IEC 62304, ThreadX).
- BLE para sync com phone.
- HIPAA + FDA cleared.
- Lifecycle gerenciado (V&V documentation).

### Arquetipo Emb-D — Automotive / Safety-Critical

**Contexto:** ECU automotive, control systems mission-critical.

**Combinacao base:**
- ARM Cortex-R / safety-cert MCU.
- AUTOSAR Classic OR Adaptive AUTOSAR.
- ISO 26262 (ASIL-A a ASIL-D).
- CAN / FlexRay / Ethernet automotive.
- Validation rigorosa.

### Arquetipo Emb-E — Battery-Operated Long-Life Sensor

**Contexto:** sensor com bateria CR2032 que dura 5+ anos (asset tracking, environmental).

**Combinacao base:**
- Nordic nRF52 / TI CC13xx ultra-low-power.
- BLE OR LoRaWAN.
- Deep sleep 99% do tempo.
- Sem cloud direto (gateway-mediated).

### Arquetipo Emb-F — DIY / Maker / Educational

**Contexto:** plataforma para makers (Arduino, Raspberry Pi Pico, ESP32 DevKit).

**Combinacao base:**
- Stack acessivel (Arduino IDE, MicroPython, CircuitPython).
- Mais foco em learnability que em rigor.
- Comunidade ativa, exemplos.

---

## Gatilhos de deteccao

### Modalidade explicita

- Termos: "firmware", "embedded", "IoT", "device", "dispositivo conectado", "microcontroller", "MCU", "ESP32", "STM32", "Arduino", "Raspberry Pi", "RTOS", "FreeRTOS", "Zephyr", "ARM Cortex", "BLE", "Zigbee", "LoRaWAN", "Matter", "MQTT", "Modbus".

### Modalidade implicita

- Briefing menciona "sensor", "monitor remoto", "data acquisition" -> sensoriamento embedded.
- Briefing menciona "wearable", "rastreador", "bateria longa" -> low-power embedded.
- Briefing menciona "controle de equipamento" -> industrial / automation.

---

## Anti-padroes especificos embedded

- **malloc / free em hot path.** Heap fragmentation kills.
- **Loop polling sem yield.** RTOS task que nunca dorme = bloqueia outras.
- **OTA sem signature verification.** Vetor de ataque + bricking.
- **OTA sem A/B partition.** Update fail = brick.
- **Logs verbose em prod.** Mata flash (write cycles), bateria, banda.
- **WiFi always ON.** Mata bateria em poucos dias.
- **Sem watchdog.** Freeze = device unreachable ate factory reset.
- **Secure element ignorado.** Crypto chave em flash plain = facil clonagem.
- **Certification deixada pro fim.** Hardware-firmware coupling pode falhar testes; mudancas tardias caras.

---

## Conexao com core e outras plataformas

### Heranca do core

11 camadas, 15 padroes, 14 heuristicas: aplicaveis com refinamentos.

### Refinamentos sobre o core

- 6 camadas novas (HAL, RTOS, Communication Stack, Power Management, OTA, Secure Element).
- 9 padroes especificos.
- 14 heuristicas especificas.

### Cross-platform consistency

| Eixo embedded | Regra ↔ outras superficies |
|----------------|----------------------------|
| Mobile companion app | BLE commissioning + provisioning. Phone como UI temporaria. |
| Cloud backend | MQTT / CoAP / HTTP uplink. Device Shadow / Twin. |
| OTA fleet | Backend gerencia campaigns; device consume manifest. |

---

## Limites

- Stack (RTOS, MCU choice) -> Stack Gate.
- Certification path -> lens-20-governance.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Axes:** `_core/ABSTRACTION/embedded-iot/AXES_CATALOG.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 6 camadas + 9 padroes + 14 heuristicas + 6 arquetipos + 9 anti-padroes. |

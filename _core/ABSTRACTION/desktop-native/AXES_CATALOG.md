# ABSTRACTION/desktop-native/AXES_CATALOG — Eixos de Abstracao para Desktop Native

**Tipo:** Documento canonico — eixos especificos para apps desktop.
**Companheiro:** `_core/ABSTRACTION/desktop-native/TAXONOMY.md`.

---

## Filosofia

Desktop apps cobrem espectro amplo (cross-platform Electron/Tauri ate native AppKit/WPF). Eixos desktop derivam de OS integration, distribuicao multipla, auto-update responsavel, code signing.

---

## Refinamentos dos 18 eixos genericos sob lente desktop

### Eixo 1 — Provider Abstraction em desktop

Provider = libs embutidas + servicos OS (Keychain, Credential Manager, Notification Center).

### Eixo 2 — Environment Abstraction em desktop

Build configurations (Debug / Beta / Stable). Update channels (canary / beta / stable).

### Eixo 10 — Resource Abstraction em desktop

CPU/RAM/disco do device. Pode ser amplo (workstation) ou restrito (laptop em battery). Detectar power state.

### Eixo 12 — Identity Abstraction em desktop

OAuth via browser nativo (open in default browser) + callback via URL scheme registrado. Token storage em system keychain.

### Eixo 14 — Execution Abstraction em desktop

Main thread / Worker threads / Background processes / Headless / Tray-resident.

### Eixo 16 — Localization Abstraction em desktop

OS locale detection + bundle resources per locale. RTL via framework.

### Eixo 17 — Event Abstraction em desktop

OS events: power, network, sleep, locale change, screen connect/disconnect, accessibility focus change. Subscribe via APIs.

### Eixo 18 — State Abstraction em desktop

Workspaces / projetos persistentes em disco. Recent files. Window restoration on relaunch.

---

## Eixos novos especificos de desktop

### Eixo desk-1 — Framework Strategy — "qual stack desktop"

Electron, Tauri, Flutter Desktop, .NET MAUI, native (AppKit / WPF / GTK), Qt, web view embarcado. Trade-offs: bundle size, performance, native feel, dev experience.

### Eixo desk-2 — Distribution Channel Strategy — "como distribuir"

Direct download (.dmg / .exe / .AppImage), App Store (Mac App Store / Microsoft Store), package managers (Homebrew, winget, Snap, Flatpak), enterprise.

### Eixo desk-3 — Update Strategy — "como push updates"

Sparkle (macOS), Squirrel.Windows, Tauri Updater, electron-updater, App Store auto-update. Channels (stable/beta/alpha). Delta updates.

### Eixo desk-4 — Code Signing & Notarization Strategy

Apple Developer Cert + Notarization (macOS). Authenticode Cert (Windows) — EV cert para SmartScreen reputation. GPG signing Linux.

### Eixo desk-5 — OS Integration Depth — "quanto integrar com OS"

Tray icon, global shortcuts, file associations, URL schemes, Spotlight integration, accessibility a11y, AppleScript / COM, native menu bar, dock badges, jump lists.

### Eixo desk-6 — Single-Instance vs Multi-Instance Strategy

Tipicamente single (file open foca window) vs multi (editors). Decisao impacta IPC + state management.

### Eixo desk-7 — Sandbox & Entitlements Strategy

App Store macOS exige sandboxing + entitlements explicitos. Direct download nao precisa. Trade-off: distribuicao vs capacidade.

### Eixo desk-8 — Auto-Launch Strategy — "rodar quando OS liga"

Login Items macOS, Startup Registry Windows, .desktop Autostart Linux. Background mode com tray icon.

### Eixo desk-9 — Plugin / Extension Architecture (se aplica)

Para tools extensiveis (VSCode, Figma, Sketch): plugin API, marketplace, sandboxing de plugins.

---

## Cross-platform consistency

| Eixo desktop | Regra ↔ backend |
|--------------|-------------------|
| Auth | OAuth nativo open in browser + URL scheme callback |
| Sync | Backend source of truth, desktop cache local |
| Feature Flag | Remote Config backend + cache local |
| Updates | Auto-updater consume manifest backend |

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 8 refinamentos + 9 eixos especificos. |

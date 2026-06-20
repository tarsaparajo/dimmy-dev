# ABSTRACTION/desktop-native/TAXONOMY — Refinamentos de Abstracao para Desktop Nativo

**Tipo:** Documento canonico — taxonomia de abstracao especifica para apps desktop (Windows, macOS, Linux).
**Consumidor primario:** `abstraction-foresight` quando briefing detecta superficie desktop.
**Companheiro:** `_core/ABSTRACTION/desktop-native/AXES_CATALOG.md`.
**Heranca canonica:** complementa `_core/ABSTRACTION/core/TAXONOMY.md`.

---

## Filosofia

Desktop apps cobrem amplo espectro de tecnologias com decisoes estruturais distintas:

1. **Frameworks cross-platform vs native.** Electron (Chromium + Node), Tauri (WebView nativo + Rust), Flutter Desktop, .NET MAUI, Qt, JavaFX, Swift+SwiftUI macOS, AppKit, WPF/WinUI, GTK, Cocoa. Cada um tem trade-off de bundle size, performance, native integration, dev experience.

2. **OS integration profunda.** Apps desktop **integram** com OS: tray icon / menu bar, notifications, file associations, URL schemes (com://), Spotlight / Windows Search integration, Quick Look, drag-and-drop, AppleScript / COM automation, accessibility APIs.

3. **Distribuicao multipla.** Direct download (.dmg/.exe/.AppImage), App Store (Mac App Store, Microsoft Store), Homebrew, Chocolatey, Scoop, winget, Snap, Flatpak, .deb/.rpm.

4. **Auto-update e responsabilidade do app.** Sem store gatekeeping para direct download. App precisa de auto-update mechanism (Sparkle macOS, Squirrel.Windows, Tauri Updater, electron-updater).

5. **Code signing obrigatorio.** Apple Developer + Notarization (macOS), Authenticode (Windows), distribuir unsigned = warning scary para usuario.

6. **Local-first nativo.** Desktop apps tem disco amplo, sem cota. SQLite, ficheiros, banco embarcado, IPC com outros apps.

7. **Single-instance lifecycle.** Tipicamente usuario espera 1 instancia. Abrir segundo .exe deve focar instancia existente.

---

## Camadas refinadas (sob lente desktop)

### Provider (Strategy) — desktop

Provider = bibliotecas embarcadas + backend proprio + servicos OS:
- Auth provider via OAuth web flow OR system keychain (macOS Keychain, Windows Credential Manager, libsecret Linux).
- Update provider (Sparkle, Squirrel, Tauri Updater).
- Crash reporter (Sentry, Bugsnag, Crashpad).
- Telemetry (anonymous via OS-respect dialog).

### External System — desktop

- Backend proprio.
- File system local (livre, mais responsabilidade).
- OS APIs (notifications, tray, shortcuts, accessibility, AppleScript, COM, DBus).
- Outros apps via URL schemes, IPC, named pipes, sockets.
- Devices (USB via WebUSB / native, printers, scanners).

### Camadas novas (especificas desktop)

#### Camada nova desk-1 — Main Process vs Renderer Process

Em Electron / Tauri: dois processos com responsabilidades distintas. Main = OS-level operations + window management; Renderer = UI / web content (Chromium / WebView).

#### Camada nova desk-2 — IPC (Inter-Process Communication)

Main ↔ Renderer comunica via IPC (ipcMain/ipcRenderer em Electron, invoke/listen em Tauri). Cuidado com security boundary (sanitize).

#### Camada nova desk-3 — OS Integration Layer

Tray / Menu Bar, Notifications, Dock, Taskbar, File Associations, URL Schemes, Auto-Launch, Spotlight/Search, Accessibility (a11y).

#### Camada nova desk-4 — Native Module Bridge

Quando precisa de codigo nativo (C/C++/Rust/Swift) alem do framework. Node N-API, Tauri commands, FFI.

---

## Padroes de composicao especificos de desktop

| # | Padrao | Pergunta que responde | Exemplo |
|---|--------|------------------------|---------|
| d1 | **Main / Renderer Process Split** | Como dividir codigo seguro de codigo UI? | Main: SQLite, file system, OS calls. Renderer: React, UI state. IPC mediates. |
| d2 | **Single-Instance Lock** | Como garantir apenas 1 instancia do app? | `app.requestSingleInstanceLock()` Electron; Mutex Windows; flock Linux; bundleIdentifier macOS. |
| d3 | **Tray Application** | Como manter app rodando background com icone tray? | Tray icon + window hidden + restore via click. |
| d4 | **Auto-Updater** | Como push updates sem store? | Sparkle (macOS), Squirrel.Windows, Tauri Updater, electron-updater. Semver + delta updates. |
| d5 | **Code Signing + Notarization** | Como evitar warning scary ao usuario? | Apple Developer cert + Notarization (macOS), Authenticode cert (Windows). EV cert para Windows SmartScreen reputation. |
| d6 | **Deep Link / Protocol Handler** | Como app responde a URL custom? | Register `myapp://` URL scheme no Info.plist (macOS) / Registry (Windows). |
| d7 | **File Association** | Como app abre files de tipo X? | Info.plist UTI / Registry FileExt. |
| d8 | **Drag-and-Drop** | Como aceitar arquivos arrastados? | Renderer onDrop + Main file path forward + permissions. |

---

## Painel administrativo — componentes para desktop

| Componente | Manifestacao desktop |
|------------|------------------------|
| Feature Flags | Backend Remote Config + local cache |
| Update | Auto-Updater com channel (stable/beta/alpha) |
| Crash Reporter | Sentry / Bugsnag / Crashpad |
| Telemetry | Anonymous opt-in respect (especialmente macOS / privacy) |
| License | Activation server backend (paid apps) OR free |
| Auto-Launch | Per-OS API (LSSharedFileList macOS, Registry Run key Windows, .desktop Autostart Linux) |

---

## Heuristicas especificas de desktop

- **Unsigned app = morte na adocao.** macOS abre alerta "developer cannot be verified". Windows SmartScreen warning. Code signing nao e opcional.

- **Notarization Apple e obrigatorio desde 10.14.5.** Stapling do ticket no .dmg / .app.

- **Auto-Update delta > full update.** Usuarios em conexoes lentas. Sparkle delta updates: download so do diff.

- **Single-instance OR multi-instance e decisao de UX, nao default.** Maioria das apps = 1 instancia (file open foca janela existente). Code editors = multi-instance OK.

- **Memory leak mata em uso longo.** Desktop apps rodam horas / dias. Renderer process Electron acumula. Pol crashes mensais sao normais em apps longos sem rigor.

- **Native menus respeitam OS conventions.** macOS: menu bar global. Windows / Linux: per-window. SwiftUI/AppKit/Electron-Builder fazem por voce mas precisa configurar.

- **Acessibilidade exige integracao a11y nativa.** VoiceOver (macOS), Narrator (Windows), Orca (Linux). Electron passes via Chromium; Tauri / native = trabalho manual.

- **DPI scaling.** Retina, 4K, multiplos monitores com DPI diferentes. Framework moderno cuida; CSS pixels precisam de @media queries.

- **High contrast / dark mode do OS.** macOS NSAppearance, Windows DWM_USE_IMMERSIVE_DARK_MODE, GNOME color scheme. Respeitar.

- **Idle detection.** App quer pause em idle? Detectar via OS APIs (LSGetCurrentTime macOS, LASTINPUTINFO Windows, idle-time Linux).

- **Power state.** App em battery vs AC pode mudar behavior. APIs OS.

- **Sandbox macOS.** Mac App Store exige sandboxing. Limita acesso a filesystem (so via NSOpenPanel), network (sem unrestricted), child processes. Trade-off contra distribuicao.

- **Hardened Runtime + Entitlements (macOS).** Especifica privilegios. Sem certo entitlement, certas APIs falham silently.

- **Logs estruturados em location padrao.** macOS: ~/Library/Logs/{App}/. Windows: %APPDATA%\{App}\Logs\. Linux: ~/.local/share/{App}/logs/. XDG spec Linux.

---

## Arquetipos de produto desktop

### Arquetipo Desk-A — Productivity Standalone

**Contexto:** app desktop standalone (editor, ferramenta, conversor). Backend opcional.

**Combinacao base:**
- Electron / Tauri / native conforme stack do time.
- SQLite local.
- Auto-updater self-hosted.
- Crash reporting opt-in.
- Sem ou minimo backend.

### Arquetipo Desk-B — Desktop Companion App

**Contexto:** desktop e companion de produto web/mobile principal (Slack desktop, Discord, Spotify, 1Password).

**Combinacao base:**
- Backend = mesmo do produto web.
- Auth = mesma do produto web (OAuth flow nativo).
- Offline cache + sync.
- OS integration profunda (tray, notifications, global shortcuts).

### Arquetipo Desk-C — Power User Tool

**Contexto:** ferramenta de poder (DBeaver, Postman, Insomnia, TablePlus, Sequel Pro).

**Combinacao base:**
- Plugins / extensoes do proprio app.
- Workspaces / projetos persistentes.
- Sync opcional via cloud.
- Vendas via licenca local OR subscription.

### Arquetipo Desk-D — Enterprise / Managed

**Contexto:** app distribuido por IT corporativo (MDM macOS, GPO Windows, Endpoint Manager).

**Combinacao base:**
- Configuracao via OS-level policy (preferences managed).
- Auto-update controlado pelo IT (canal enterprise).
- SSO corporativo.
- Compliance heavy (FIPS, encryption mandatory).

### Arquetipo Desk-E — Native-Only macOS / Windows

**Contexto:** app que abraca exclusivamente uma plataforma (Things 3 macOS, Notion Calendar macOS, Visual Studio Windows).

**Combinacao base:**
- Stack nativa (SwiftUI/AppKit macOS, WPF/WinUI Windows).
- Distribuicao via App Store + direct.
- iCloud / OneDrive integration.
- HIG / Fluent Design compliance.

---

## Gatilhos de deteccao

### Modalidade explicita

- Termos: "desktop", "Mac app", "Windows app", "Linux app", "Electron", "Tauri", "Flutter Desktop", ".NET MAUI", "AppKit", "SwiftUI", "WPF", "WinUI", "Qt", "menu bar", "system tray".

### Modalidade implicita

- Briefing menciona "abrir arquivos do tipo X" -> File Association.
- Briefing menciona "atalho global de teclado" -> Global Shortcut.
- Briefing menciona "rodar quando computador liga" -> Auto-Launch.
- Briefing menciona "comunicar com outro app" -> URL Scheme / AppleScript / COM.

---

## Anti-padroes especificos desktop

- **Distribuir unsigned.** Alerta scary, baixa adocao.
- **Auto-update sem rollback.** Update quebra app, usuarios bloqueados.
- **Multi-instance quando deveria ser single.** File open abre nova janela e nao foca existente.
- **Bundle 200MB desnecessario.** Electron inclui Chromium = pesado. Tauri usa WebView nativo = leve. Decisao.
- **Esquecer high-DPI.** App pixelado em Retina.
- **Esquecer dark mode.** App branco bright em ambiente escuro.
- **Menu bar customizado ignorando OS conventions.** Confusao.
- **Notification spam.** OS limita; usuarios desativam.
- **Crash em config change (resolution, monitor disconnect).** UI fragile.
- **Logs em /tmp.** OS limpa; user-facing logs precisam de location padrao.

---

## Conexao com core e outras plataformas

### Heranca do core

11 camadas, 15 padroes, 14 heuristicas: aplicaveis.

### Refinamentos sobre o core

- 4 camadas novas (Main/Renderer Split, IPC, OS Integration, Native Module Bridge).
- 8 padroes especificos.
- 13 heuristicas especificas.

### Cross-platform consistency

| Eixo | Regra desktop ↔ backend |
|------|---------------------------|
| Auth | OAuth web flow nativo (open URL no browser, callback via URL scheme) |
| Sync | Igual mobile — backend source of truth, desktop cache local |
| Feature Flag | Backend Remote Config + cache local |
| Updates | Auto-updater consume manifest do backend |

---

## Limites

- Stack (Electron vs Tauri vs native) -> Stack Gate.
- Branding desktop UI -> lens-05-experience / lens-06-ui-macro.

---

## Referencias cruzadas

- **Core:** `_core/ABSTRACTION/core/TAXONOMY.md`
- **Axes:** `_core/ABSTRACTION/desktop-native/AXES_CATALOG.md`

## Historico de versoes

| Versao | Data | Mudancas |
|--------|------|----------|
| 1.0.0 | 2026-05-27 | v1.12.0 inicial. 4 camadas + 8 padroes + 13 heuristicas + 5 arquetipos. |

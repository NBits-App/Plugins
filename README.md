# NBits Plugins

Verbinde [NBNote](plugins/nbnote/) mit deinem lokalen KI-Agenten. Danach kannst du zum Beispiel sagen „Erkläre mir die markierte Skizze in NBNote“ oder „Ordne das ausgewählte Diagramm von unten nach oben an“.

## Automatisch einrichten lassen

Gib deinem Agenten auf dem Rechner mit NBNote diesen Auftrag:

> Richte NBNote in deinem aktuellen Client ein. Lies https://github.com/NBits-App/Plugins/blob/main/SETUP.md und folge der Anleitung. Verwende möglichst das Plugin, sonst lokales MCP oder den Skill mit CLI. Prüfe die Verbindung mit der Hilfe, ohne eine Notiz zu öffnen.

Das Repository ist privat. Falls der Agent den Link nicht öffnen kann, klone es mit deiner GitHub-Anmeldung und gib ihm die lokale Datei [SETUP.md](SETUP.md). Teile keine Zugangsdaten im Chat.

```sh
git clone https://github.com/NBits-App/Plugins.git
cd Plugins
```

## Installation

Du brauchst eine NBNote-Installation mit der **CLI** (`nbnote.exe` unter Windows, `nbnote` unter Linux) und einen Client mit lokalem Zugriff auf denselben Rechner. Das Plugin enthält den [Skill](plugins/nbnote/skills/nbnote/SKILL.md) und die Startkonfiguration für den in NBNote enthaltenen MCP-Server. Es installiert die Anwendung selbst nicht.

Teste zuerst `nbnote help mcp`. Funktioniert der Aufruf auch aus der Umgebung deines Clients, verwende den geklonten Ordner als Katalog. Andernfalls siehe [CLI außerhalb des PATH](#cli-außerhalb-des-path). Wähle **einen** Installationsweg pro Client.

### Codex und ChatGPT Desktop

Im Katalogordner mit installierter Codex-CLI:

```sh
codex plugin marketplace add .
codex plugin add nbnote@nbits
codex plugin list --marketplace nbits
```

In ChatGPT Desktop mit demselben lokalen Profil die App bei Bedarf neu starten und unter **Plugins** die Quelle **NBits** und das Plugin **NBNote** prüfen. Einen lokal ausgeführten Chat verwenden. Falls dein Client keine lokalen Plugins lädt, verwende die [MCP-Einrichtung](#ohne-plugin).

Bei funktionierendem GitHub-Zugriff kann Codex die Quelle auch direkt mit `codex plugin marketplace add NBits-App/Plugins` registrieren. Das ersetzt den ersten Befehl.

### Claude Code

Im Katalogordner:

```sh
claude plugin marketplace add ./
claude plugin install nbnote@nbits --scope user
claude plugin list
```

Alternativ direkt in Claude Code mit GitHub-Zugriff:

```text
/plugin marketplace add NBits-App/Plugins
/plugin install nbnote@nbits
```

### Antigravity

Im Katalogordner den einzelnen Plugin-Ordner installieren:

```sh
agy plugin validate ./plugins/nbnote
agy plugin install ./plugins/nbnote
agy plugin list
```

Die Liste sollte einen Skill und einen MCP-Server namens `nbnote` zeigen. Die Dateien `mcp.json` und `mcp_config.json` bedienen unterschiedliche Versionen des Plugin-Laders. Es ist keine zusätzliche Registrierung nötig.

### CLI außerhalb des PATH

Im geklonten Repository mit Python 3.9 oder neuer eine **lokale Kopie** vorbereiten. Ersetze den Beispielpfad durch den tatsächlichen Pfad deiner CLI.

```powershell
python tools/prepare.py --exe "C:\Programme\NBNote\nbnote.exe" --output "$HOME\nbits-local"
cd "$HOME\nbits-local"
```

```sh
python3 tools/prepare.py --exe "/opt/nbnote/nbnote" --output "$HOME/nbits-local"
cd "$HOME/nbits-local"
```

Führe dort die Befehle für deinen Client mit `.` bzw. `./plugins/nbnote` aus. Im portablen Plugin startet ein kleiner lokaler Python-Helfer die CLI. Python muss dafür auch im PATH des Clients liegen. Die Kopie enthält deinen lokalen Pfad und bleibt auf diesem Gerät. Sie sollte so lange bestehen, wie dein Client sie als Quelle verwendet. Das Skript prüft den MCP-Server und erzeugt die Kopie. Bestehende abweichende Dateien, dein PATH und Client-Einstellungen bleiben unverändert. Ohne `--output` prüft es nur den Server.

## Ohne Plugin

### Lokaler MCP-Server

Falls dein Client lokale stdio-Server unterstützt, trage `nbnote` als Namen, den absoluten CLI-Pfad als Programm und `mcp` als einziges Argument ein. Bei Clients mit `mcpServers` sieht ein Eintrag zum Beispiel so aus:

```json
{
  "mcpServers": {
    "nbnote": {
      "command": "C:\\Programme\\NBNote\\nbnote.exe",
      "args": ["mcp"]
    }
  }
}
```

Ergänze nur den Eintrag `nbnote`. Behalte alle vorhandenen Server. Wenn die CLI bereits im PATH liegt, kannst du stattdessen den passenden Befehl nutzen:

| Client | Befehl |
| --- | --- |
| Codex | `codex mcp add nbnote -- nbnote mcp` |
| Claude Code | `claude mcp add --scope user --transport stdio nbnote -- nbnote mcp` |
| Antigravity | `agy mcp add nbnote nbnote mcp` |

### Nur Skill oder Terminal

Kopiere den Ordner [skills/nbnote](plugins/nbnote/skills/nbnote/) mit seiner `SKILL.md` in das persönliche Skills-Verzeichnis deines Clients. Ein eigenständiger Skill benötigt ein Terminal mit Zugriff auf die CLI oder einen bereits eingerichteten MCP-Server. Ohne Skill-Unterstützung kann der Agent die Datei als Anleitung lesen und die CLI direkt verwenden.

## Erste Verwendung

1. Starte NBNote. Öffne die gewünschte Notiz und markiere bei Bedarf einen Bereich.
2. Starte einen neuen lokalen Chat. Frage „Was ist in meiner aktuellen NBNote-Auswahl zu sehen?“
3. Der Agent startet die Kopplung. Vergleiche den Code im Augenmenü des gewünschten Fensters und bestätige mit **Zulassen**. Nach einem Neustart kann eine neue Kopplung nötig sein.

Unter **Einstellungen → Allgemein → KI-Agenten dürfen** kannst du Rechte einschränken. Geschlossene Dateien sind bei aktiviertem Dateizugriff auch ohne Fensterkopplung erreichbar. Der Server startet lokal. Angeforderte Texte und Bilder können über den Client an dessen Modellanbieter gehen. Ein reiner Web- oder Cloud-Chat erhält durch die lokale Installation keinen Zugriff auf deinen PC.

## Updates und Entfernen

- Bei einer lokalen Git-Quelle im ursprünglichen Klon `git pull --ff-only` ausführen. Für lokale Kopien mit festem Programmpfad eine neue Kopie erzeugen und die Quelle im Client umstellen. Den privaten Katalog auf jedem Gerät separat einrichten.
- Den Katalog im Client aktualisieren und das Plugin bei Bedarf neu installieren. Bei direkt eingebundenem Git-Katalog helfen `codex plugin marketplace upgrade nbits` bzw. `claude plugin marketplace update nbits`.
- Entfernen mit `codex plugin remove nbnote@nbits`, `claude plugin uninstall nbnote@nbits` oder `agy plugin uninstall nbnote`. Bei manueller Einrichtung nur den eigenen MCP-Eintrag bzw. Skill entfernen. Eine laufende Kopplung kannst du in NBNote über das Augenmenü beenden.

Weitere Informationen in den Herstelleranleitungen für [Codex und ChatGPT](https://developers.openai.com/plugins/build/plugins/), [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces) und [Antigravity](https://antigravity.google/docs/plugins/).

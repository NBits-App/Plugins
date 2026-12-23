# NBNote im aktuellen Agenten einrichten

Führe diese Anleitung aus, wenn der Nutzer dich mit der Einrichtung von NBNote beauftragt hat. Ziel ist eine funktionierende Integration auf diesem Gerät im aktuellen Client. Verwende den kleinsten passenden Installationsweg. Richte weitere Clients nur auf Wunsch ein.

## 1. Bestand und Zugriff prüfen

- Bestimme aus deiner Laufzeit, in welchem Client und auf welchem Gerät du arbeitest. Installierte Programme allein sagen nichts über den aktiven Client aus. Im Zweifel frage gezielt nach. Prüfe verfügbare Werkzeuge, Plugin-Liste, MCP-Server und Skill-Verzeichnisse. Ist NBNote bereits funktionsfähig, gehe direkt zur Prüfung in Schritt 4.
- Benötigt wird lokaler Zugriff auf den Rechner, auf dem NBNote läuft. In einer reinen Cloud-, Browser-, Container- oder SSH-Sitzung ohne diesen Zugriff nenne die fehlende Verbindung. Richte keinen öffentlichen Dienst ein. In T3 Code verwende für MCP-Änderungen die vorgesehene Serververwaltung.
- Nutze eine vorhandene vertrauenswürdige Kopie von `NBits-App/Plugins` oder klone `https://github.com/NBits-App/Plugins.git` über die vorhandene Git-Anmeldung in einen freien, dauerhaften Nutzerordner. Sind die Dateien bereits lokal vorhanden, ist ein zweiter Download unnötig. Fordere keine Tokens im Chat an. Prüfe die verwendeten Manifeste und Hilfsskripte vor Ausführung.
- Finde die vertrauenswürdige CLI über `Get-Command nbnote -CommandType Application` bzw. `command -v nbnote`, neben der installierten NBNote-App oder bei einem vorhandenen NBNote-Entwicklungscheckout unter `target/release` bzw. `target/debug`. Prüfe den Ursprung und rufe `nbnote help mcp` auf. Verwende die CLI, nicht die Fensteranwendung. Fehlt sie, frage nach dem Installationsort oder einer NBNote-Version mit CLI. Installiere kein namensgleiches Paket aus einer Paketverwaltung.

## 2. Bevorzugt das Plugin installieren

Nutze die Registry des Clients und dessen Benutzerprofil. Bewahre bestehende Quellen, Einstellungen und Berechtigungen. Prüfe vor jedem Schreibzugriff, ob die Quelle `nbits` oder der Name `nbnote` schon anderweitig belegt ist. Keine fremden Einträge überschreiben, keine doppelten Server und keine manuelle Bearbeitung eines Plugin-Caches. Respektiere Bestätigungen, Organisationsrichtlinien und ausdrücklich deaktivierte Integrationen.

Ist die CLI für den Client im PATH verfügbar, verwende den Stammordner dieses Repositorys als Katalog. Sonst erstelle mit Python 3.9 oder neuer eine lokale Kopie außerhalb des Checkouts:

```text
python tools/prepare.py --exe "<absoluter CLI-Pfad>" --output "<neuer dauerhafter Katalogordner>"
```

Der Befehl prüft die MCP-Hilfe und setzt den Pfad in der Kopie. Verwende bei Bedarf `python3`. Veröffentliche diese Kopie nicht. Bei portablen Plugins startet die Kopie die CLI über Python. Fehlt Python im PATH des Clients, verwende Schritt 3 mit absolutem Pfad. Ersetze in den folgenden Befehlen `<Katalog>` durch den ausgewählten absoluten Ordner. Prüfe die Syntax deiner Version mit der eingebauten Hilfe.

| Aktiver Client | Vorgehen |
| --- | --- |
| Codex oder ChatGPT Desktop mit lokalem Codex-Profil | `codex plugin marketplace add "<Katalog>"`, dann `codex plugin add nbnote@nbits`. In ChatGPT Desktop ggf. über **Plugins** aktivieren. |
| Claude Code | `claude plugin marketplace add "<Katalog>"`, dann `claude plugin install nbnote@nbits --scope user`. |
| Antigravity | `agy plugin validate "<Katalog>/plugins/nbnote"`, dann `agy plugin install "<Katalog>/plugins/nbnote"`. |
| Anderer Client | Falls er das Agent-Plugins-Format unterstützt, nutze seinen dokumentierten Import für `<Katalog>/plugins/nbnote`. Andernfalls weiter mit Schritt 3. |

Bei einer vorhandenen passenden Quelle nur fehlende Schritte ergänzen. Bei einem Konflikt mit einer bestehenden Installation untersuche die Ursache. Bei einer erforderlichen Benutzerbestätigung oder einem Neustart keine zweite Installation anlegen.

## 3. Ohne Plugin

- **Lokales MCP verfügbar** – Registriere einen stdio-Server namens `nbnote` über den offiziell unterstützten Weg des Clients. Programm ist der absolute vertrauenswürdige CLI-Pfad. Argumentliste ist `["mcp"]`. Es gibt keine URL, keinen API-Schlüssel und keine zusätzlichen Umgebungsvariablen. Siehe die [Beispiele](README.md#ohne-plugin). Falls der Client zusätzlich eigenständige Skills liest, installiere den Skill nur, wenn er noch fehlt.
- **Skills und Shell verfügbar** – Kopiere den Ordner `plugins/nbnote/skills/nbnote` in das vom Client unterstützte persönliche Skill-Verzeichnis. Die Zieldatei heißt `nbnote/SKILL.md`. Bei fehlendem PATH ergänze nur in dieser Kopie den ermittelten CLI-Pfad für lokale Aufrufe. Prüfe die Erkennung im Client.
- **Nur Shell verfügbar** – Nutze die CLI mit dem absoluten Pfad und lies den Skill für die laufende Sitzung. Melde ausdrücklich, dass keine dauerhafte Installation erfolgt ist.
- **Kein lokaler Ausführungsweg** – Erkläre, welche Client-Funktion fehlt. Eine Textanleitung allein kann die App nicht steuern.

## 4. Ergebnis nachweisen

1. Prüfe die Registrierung mit der Plugin-, MCP- oder Skill-Liste des Clients. Für MCP prüfe, ob das Werkzeug `nbnote` sichtbar ist. Rufe darüber `{"args":["help","inspect"]}` auf. Im reinen CLI-Modus verwende `nbnote help inspect`. Alternativ prüft `python tools/prepare.py --exe "<CLI-Pfad>"` den lokalen Server separat. Diese Prüfung allein belegt noch keine Verbindung des Clients.
2. Keine Notiz lesen oder verändern, keine Rechte setzen und keine Sitzung koppeln, nur um die Installation zu testen. Beim ersten echten Auftrag in einer offenen Notiz den Nutzer den Code im Augenmenü des gewünschten Fensters bestätigen lassen.
3. Melde knapp den verwendeten Client, den Installationsweg, geänderte Orte und die bestandenen Prüfungen. Trenne installiert, im Client geladen und mit einer Notiz gekoppelt. Falls ein neuer Chat, Neustart oder Klick erforderlich ist, nenne genau diesen nächsten Schritt. Bei Fehlern entferne ausschließlich selbst angelegte, eindeutig zugeordnete unvollständige Einträge.

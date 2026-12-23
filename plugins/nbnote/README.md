# NBNote

Bearbeite die aktuelle Auswahl, stelle Fragen zu handschriftlichen Notizen oder zeichne ein Diagramm. Das Plugin nutzt die lokal installierte NBNote-CLI über `nbnote mcp`. Der Skill erklärt die Arbeit mit der geöffneten Notiz.

Starte NBNote, markiere einen Bereich und frage „Was steht in meiner NBNote-Auswahl?“ Vergleiche bei der ersten Kopplung den Code im Augenmenü des gewünschten Fensters. Unter **Einstellungen → Allgemein → KI-Agenten dürfen** kannst du Rechte entziehen. Notizinhalte und Bilder, die der Agent abruft, können an seinen Modellanbieter gelangen.

Die [Installationsanleitung](https://github.com/NBits-App/Plugins#installation) enthält auch die Einrichtung ohne Plugin.

Direkt in Claude Code bei vorhandenem GitHub-Zugriff und CLI im PATH:

```text
/plugin marketplace add NBits-App/Plugins
/plugin install nbnote@nbits
```

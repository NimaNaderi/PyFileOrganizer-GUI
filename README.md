# 📂 Smart Organizer Pro - Intelligente Dateiverwaltung
> **Hinweis:** Dieses Projekt wurde ursprünglich im **[März 2025]** entwickelt und nun für Portfolio-Zwecke auf GitHub veröffentlicht.


**Smart Organizer Pro** ist eine leistungsstarke, multithreaded Desktop-Anwendung zur Automatisierung der Dateiorganisation. Entwickelt mit **Python** und **Tkinter**, hilft sie Benutzern, unordentliche Verzeichnisse aufzuräumen, indem sie Dateien in Kategorien sortiert, Duplikate entfernt und den Speicherplatz effizient verwaltet.

<img width="1127" height="878" alt="smart_organizer_pro" src="https://github.com/user-attachments/assets/52d8dca6-49f5-4142-95cf-960362a9f152" />

## 🚀 Hauptfunktionen (Key Features)

* **⚡ Multi-Threading-Architektur:** Hält die Benutzeroberfläche reaktionsfähig, selbst bei der Verarbeitung von Tausenden von Dateien.
* **🌍 Mehrsprachige Unterstützung:** Vollständig lokalisiert in **Deutsch**, **Englisch** und **Persisch (فارسی)**.
* **📊 Analyse-Dashboard:** Echtzeit-Statistiken über Dateianzahl und Größenverteilung.
* **🔄 Simulationsmodus (Dry Run):** Vorschau der Änderungen, bevor sie tatsächlich durchgeführt werden.
* **🛡️ Duplikaterkennung:** Identifiziert und entfernt doppelte Dateien mittels **MD5-Hash-Verifizierung**.
* **🔙 Undo-Funktion:** Sicheres Rückgängigmachen der letzten Operation bei Bedarf.
* **🎨 Moderne GUI:** Saubere Benutzeroberfläche mit Unterstützung für **Dark/Light Mode**.
* **📂 Rekursiver Scan:** Option zur Organisation von Dateien in Unterordnern, tief im Verzeichnisbaum.

## 🛠️ Technologie-Stack

* **Sprache:** Python 3.x
* **GUI-Framework:** Tkinter (Standardbibliothek)
* **Systemoperationen:** `os`, `shutil`, `pathlib`
* **Parallelität:** `threading` Modul für Hintergrundaufgaben
* **Hashing:** `hashlib` für Datenintegritätsprüfungen

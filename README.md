# Heldenreisen-Netzwerk IT - Automatisisierte Rechnungsstellung
Bei Fragen, gerne Beni fragen.

## Anleitung
0. Python für Windows installieren: https://www.python.org/downloads/

1. Neueste `Templates-zu-Rechnungen.exe` von [releases](https://github.com/beijn/heldenIT/releases) in neuen Ordner herunterladen. ZB. `Schatten-2025`
 
2. Templates (= Vorlagen) als Word-Datei (.docx) im selben Ordner hinterlegen.
    - Platzhalter _in der Datei_ mit **doppelten** geschweiften Klammern **mit Leerzeichen** setzen: ``{{ Platzhalter1 }}``, aber **keine Leerzeichen im Variablennamen**. Mehr Funktionen: https://docxtpl.readthedocs.io/en/latest/
    - _In Dateinamen_ Platzhalter so schreiben: `{Plathalter2}`

3. Excel-Tabelle(n) (.xlsx) auch im selben Ordner hinterlegen.
    - Spalten-Namen in der Excel und Platzhalter in der Word müssen **genau** übereinstimmen **Groß- und Kleinschreibung**.

4. Doppelklicken auf `Templates-zu-Rechnungen.exe`.
    - Die fertigen Rechnungen sind in einem neuen Unterordner "`fertig`".


## Bei Problemen

Gerne einfach Beni fragen.

- Platzhalter durch nichts ersetzt . Auf die Schreibweise der Platzhalter genau achten. Auch auf **Groß- und Kleinschreibung**

- `PermissionError: [Errno 13] Permission denied: 'fertig\\Word-Datei.docx'`: Word-Datei ist geöffnet. Schließen und nochmal versuchen.

- `jinja2.exceptions.TemplateSyntaxError: expected token 'end of print statement', got ...` oder : Ein Platzhalter in der Word-Datei enthält ein Leerzeichen (zB. `{{ Platz halter 1 }}`). Entfernen und nochmal versuchen (zB. `{{ Platzhalter_1 }}`).

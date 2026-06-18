# Schelling-Segregationsmodell

Eine einfache Python-Implementierung des **Schelling-Segregationsmodells** zur Simulation, wie lokale Nachbarschaftspräferenzen zu großräumigen Segregationsmustern führen können.
Dieses Projekt modelliert die Wohnsegregation mithilfe eines gitterbasierten Agentensystems.
Agenten gehören einer von zwei Gruppen an (**rot** oder **blau**) und bewerten ihre Zufriedenheit anhand der Zusammensetzung ihrer Nachbarzellen.

## Installation / Voraussetzungen

Benötigte Software: Python 3.9, Visual Studio

Clone the repository:
            bash id="z08c1s"
            git clone https://github.com/yourusername/schelling-segregation-model.git
            cd schelling-segregation-model

Install dependencies:
            bash id="f1r0e6"
            pip install numpy matplotlib

## Nutzung

Führen Sie die Simulation aus:

bash id="6oqxzr"
python schelling_model.py


Das Skript führt folgende Schritte aus:

* Erstellen des Ausgangsgitters
* Anzeigen des Ausgangszustands
* Simulieren der Agentenbewegungen
* Berechnen der Segregationsgrade
* Anzeigen des Endzustands

In der Markdown Datei 'report.md' ist der Bericht zum Modell verfügbar. Im Ordner 'images' können die zugehörigen Abbildungen eingesehen werden.

## Struktur des Repositories

- `report.md` – Bericht
- `images/` – JPG-Grafiken für den Bericht
- `main.py` – Code

## Kontakt

Universität Graz, Institut für Umweltsystemwissenschaften

Denzel, Nella; Klammer, Marina; Karahodžić, Esma; Ramljak, Antonia

## Lizenz

This project is for academic and educational purposes.
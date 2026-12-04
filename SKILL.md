---
name: ki-vo
description: "Verordnung (EU) 2024/1689 (KI-VO / AI Act), konsolidierte deutsche Explorer-Fassung inkl. Digital Omnibus: Verbote, Hochrisiko, Transparenz, GPAI, Marktüberwachung, Sanktionen, Art. 4a/60a/75a–d. Verwenden bei AI-Act-Compliance, Klassifizierung, Anbieter-/Betreiberpflichten, CE/Registrierung und Rechtsfragen zur KI-VO."
keywords: [ki-vo, ai act, 2024/1689, 32024R1689, hochrisiko, art. 5, art. 6, art. 50, gpai, digital omnibus, ce-kennzeichnung, fria, art. 27, art. 99]
not-for: [allgemeine dsgvo-fragen ohne ki-vo-bezug, anwaltliche vertretung]
license: MIT
author: Aleksey Krivonos
updated: "2026-12-04"
---

# KI-VO (Verordnung EU 2024/1689)

**Lizenz:** MIT (Skill) — Autor **Aleksey Krivonos**. Gesetzestext: EU, siehe `NOTICE`.
**Quelle (Arbeitstext):** https://artificialintelligenceact.eu/de/ai-act-explorer/
**Grenzen:** Kein Ersatz für Rechtsberatung. Keine Pflicht/kein Verbot ohne Artikelbezug (Art. N Abs. X lit. Y). Bei Unsicherheit oder Kartenlücke das aussprechen. **Normsätze nur aus geladenen Karten** — nicht paraphrasieren, nicht aus Erwägungsgründen ableiten, wenn der Artikel präziser ist.

## Zitierprotokoll

1. Anliegen über die Routing-Tabelle auf Karten mappen.
2. Datei `ki-vo/_references/artikel-NN.md` bzw. `anhang-NN.md` laden (Index: `_references/README.md`).
3. Nur Abschnitt **Text (Explorer, Tooltips entfernt)** verwenden; Explorer-URL der Karte mitliefern.
4. Fehlt ein Buchstabe oder wirkt ein Absatz verdoppelt (Omnibus-Alt/Neu): Explorer-Karte im Browser und ggf. EUR-Lex-Ursprungsfassung gegenlesen; Unsicherheit kennzeichnen.
5. Personenbezug: DSGVO parallel (`dsgvo-*`).

## Geltende Fassung

Explorer-Konsolidierung **inkl. Digital Omnibus** (Explorer: in Kraft seit **27.7.2026**). Zusätzliche Artikel: **4a, 60a, 75a–75d**. Ursprungs-ABl. 12.7.2024 bleibt Nachweis der authentischen Erstfassung, ist aber nicht automatisch der aktuelle Wortlaut.

## Routing

| Anliegen | Primärkarten |
| :--- | :--- |
| Anwendungsbereich, Ausschlüsse | `artikel-02.md` |
| Definitionen, Rollen | `artikel-03.md` |
| KI-Kompetenz | `artikel-04.md` |
| Besondere Kategorien / Bias-Korrektur | `artikel-04a.md`, `artikel-10.md` |
| Verbote | `artikel-05.md`, `anhang-02.md` |
| Hochrisiko-Einstufung | `artikel-06.md`, `artikel-07.md`, `anhang-01.md`, `anhang-03.md` |
| Anforderungen Hochrisiko | `artikel-08.md`–`artikel-15.md`, `anhang-04.md` |
| Anbieter / Betreiber / Einführer / Händler | `artikel-16.md`–`artikel-27.md` |
| FRIA | `artikel-27.md` |
| Konformität, CE, Erklärung, Registrierung | `artikel-43.md`–`artikel-49.md`, `anhang-05.md`–`anhang-08.md`, `artikel-71.md` |
| Transparenz, Deepfake, Chatbots | `artikel-50.md` |
| GPAI, systemisches Risiko | `artikel-51.md`–`artikel-56.md`, `anhang-11.md`–`anhang-13.md` |
| Reallabore, Realtests | `artikel-57.md`–`artikel-61.md`, `artikel-60a.md` |
| Aufsicht GPAI / AI Office | `artikel-75.md`, `artikel-75a.md`–`artikel-75d.md`, `artikel-88.md`–`artikel-94.md` |
| Sanktionen | `artikel-99.md`, `artikel-100.md`, `artikel-101.md` |
| Geltung / Übergangsrecht | `artikel-113.md`, `artikel-111.md` |

Vollständiger Index: `_references/README.md`. Ablauf: `WORKFLOW.md`. Ausgabe: `TEMPLATES.md`. Begriffe: `FACTS.md`.

## Prüfung

- [ ] Karte geladen und Explorer-URL genannt?
- [ ] Absatz/Buchstabe zitiert, nicht sinngemäß erfunden?
- [ ] Rolle (Anbieter vs. Betreiber) nach Art. 3 gehalten?
- [ ] Geltung nach Art. 113 / Kartenvermerk geprüft?
- [ ] DSGVO/Sektorrecht bei Personenbezug geprüft?

## Kombinationen

- `dsgvo-*` bei Art. 2, 4a, 10, 26, 27, 50 Abs. 3, besonderen Kategorien.
- Produktrecht über Anhang I und Art. 6 Abs. 1.

## Wartung

```bash
python3 ki-vo/_build/extract.py
```

Dump aktualisieren: Explorer https://artificialintelligenceact.eu/de/ai-act-explorer/ nach `_build/source-explorer.md` speichern, danach extrahieren.

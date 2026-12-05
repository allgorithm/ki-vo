<p align="center">
  <img src="assets/logo.jpg" alt="KI-VO Skill — EU-Sterne und KI-Chip" width="220">
</p>

# KI-VO Skill

Enterprise-Skill zur **Verordnung (EU) 2024/1689** (KI-VO / AI Act) für Agenten: Routing, wörtliche Artikel-/Anhangkarten, Klassifizierungsworkflow.

- **Lizenz (Skill):** MIT — Autor **Aleksey Krivonos** (`LICENSE`, `AUTHORS`)
- **Gesetzestext:** © Europäische Union — siehe `NOTICE`
- **Arbeitstext:** [AI Act Explorer (DE)](https://artificialintelligenceact.eu/de/ai-act-explorer/)
- **Repository:** https://github.com/allgorithm/ki-vo

## Installation (Cursor / Agent Skills)

Skill-Ordner in deinen Skills-Pfad klonen (Name `ki-vo` beibehalten, damit Pfade in `SKILL.md` passen):

```bash
git clone https://github.com/allgorithm/ki-vo.git ~/.agents/skills/ki-vo
```

Alternativ nach `~/.cursor/skills/ki-vo`, wenn deine Umgebung Skills nur dort lädt. Nach Updates:

```bash
cd ~/.agents/skills/ki-vo && git pull
```

Der Agent discovert den Skill über `SKILL.md` (Feld `name: ki-vo`). Kein separates Paket-Build nötig.

## Nutzung durch den Agenten

Einstieg: `SKILL.md` → Karten in `_references/` → `WORKFLOW.md` / `TEMPLATES.md`.

## Regenerieren

```bash
python3 _build/extract.py
```

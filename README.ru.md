# Javani Creator Skills — быстрый старт

Три независимых навыка для Codex и Claude Code:

- **blender-3d-modeling** — редактируемая геометрия, персонажи, модели, проверка топологии и экспорт.
- **game-performance-optimization** — оптимизация игр для слабых ПК с измерениями FPS, времени кадра и памяти; без скрытого ухудшения качества.
- **ui-ux-quality-audit** — проверка реальных сценариев, удобства, адаптивности, доступности и оценка интерфейса.

## Установка

Скачайте или клонируйте репозиторий. Скопируйте нужную папку целиком в
`%USERPROFILE%\.codex\skills` для Codex или `%USERPROFILE%\.claude\skills` для Claude Code.
На macOS/Linux используются `~/.codex/skills` и `~/.claude/skills`.

Можно установить всё через Python (из папки репозитория):

```
python tools/install_skills.py --client codex --dry-run
python tools/install_skills.py --client codex
```

Установщик не заменяет отличающиеся существующие файлы. Для Claude Code
замените `codex` на `claude`. Перезапустите клиент или откройте новый сеанс.

## Применение

- Codex: `$blender-3d-modeling`, `$game-performance-optimization`, `$ui-ux-quality-audit`.
- Claude Code: `/blender-3d-modeling`, `/game-performance-optimization`, `/ui-ux-quality-audit`.

Укажите конкретную задачу: например, «Найди, почему моя игра тормозит на ноутбуке с 8 ГБ RAM,
измерь до и после и не ухудшай игровой процесс». Навык не создаёт отдельную модель ИИ и
не снимает лимиты клиента. Он не требует API-ключа для своих локальных утилит.

[English README](README.md) · [История изменений](CHANGELOG.md) · [Лицензия MIT](LICENSE)

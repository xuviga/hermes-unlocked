# Hermes Unlocked - Инструкции по настройке

Этот документ содержит пошаговые инструкции для создания и настройки вашего собственного репозитория `hermes-unlocked`.

## Что было изменено

Код Hermes был модифицирован для создания новой версии `hermes-unlocked` с следующими изменениями:

### Измененные файлы:

1. **`scripts/install.sh`**
   - Обновлен заголовок на "Hermes Unlocked Installer"
   - Заменены URL репозитория с `NousResearch/hermes-agent` на `xuviga/hermes-unlocked`
   - Обновлены пути установки с `hermes-agent` на `hermes-unlocked`
   - Обновлены все текстовые ссылки на "Hermes Agent" на "Hermes Unlocked"

2. **`README.md`**
   - Обновлен заголовок на "Hermes Unlocked"
   - Заменены ссылки на репозиторий
   - Обновлены команды установки
   - Обновлено описание проекта

3. **`pyproject.toml`**
   - Изменено имя пакета с `hermes-agent` на `hermes-unlocked`
   - Обновлено описание пакета
   - Заменено имя автора на `xuviga`
   - Обновлены все ссылки на `hermes-agent` на `hermes-unlocked` в зависимостях

4. **`hermes_cli/banner.py`**
   - Обновлен URL репозитория для обновлений
   - Обновлен URL релизов

5. **`acp_registry/agent.json`**
   - Обновлено описание агента
   - Обновлен URL репозитория

## Шаги для завершения настройки

### 1. Создайте новый репозиторий на GitHub

1. Перейдите на [GitHub](https://github.com/new)
2. Нажмите "New repository"
3. Введите имя репозитория: `hermes-unlocked`
4. Выберите "Public" или "Private" в зависимости от ваших предпочтений
5. **НЕ** инициализируйте репозиторий с README, .gitignore или лицензией
6. Нажмите "Create repository"

### 2. Замените `<USERNAME>` на ваше имя пользователя GitHub

Все вхождения `<USERNAME>` уже заменены на `xuviga` в следующих файлах:

- `scripts/install.sh` (строки 9, 46-47, 348)
- `README.md` (строки 8, 9, 34, 39, 44, 181, 202)
- `pyproject.toml` (строка 11)
- `hermes_cli/banner.py` (строки 130, 358, 367)
- `acp_registry/agent.json` (строка 6)

Если вы хотите использовать другое имя пользователя, замените `xuviga` на ваше имя пользователя GitHub.

**Пример:** Если ваше имя пользователя GitHub `johndoe`, замените `xuviga` на `johndoe`.

Вы можете сделать это с помощью команды поиска и замены в вашем редакторе кода:

```bash
# Пример для Linux/macOS (используя sed)
find . -type f \( -name "*.sh" -o -name "*.md" -o -name "*.toml" -o -name "*.py" -o -name "*.json" \) -exec sed -i 's/xuviga/johndoe/g' {} +

# Пример для Windows PowerShell
(Get-ChildItem -Recurse -Include *.sh,*.md,*.toml,*.py,*.json) | ForEach-Object {
    (Get-Content $_.FullName) -replace 'xuviga', 'johndoe' | Set-Content $_.FullName
}
```

### 3. Настройте Git и отправьте код в новый репозиторий

```bash
# Перейдите в директорию проекта
cd d:/codex/Hermes

# Удалите старый origin (если есть)
git remote remove origin

# Добавьте ваш новый репозиторий как origin
git remote add origin https://github.com/xuviga/hermes-unlocked.git

# Или используйте SSH (если настроен)
# git remote add origin git@github.com:xuviga/hermes-unlocked.git

# Проверьте статус изменений
git status

# Добавьте все измененные файлы
git add .

# Сделайте коммит
git commit -m "Initial commit: Hermes Unlocked fork"

# Отправьте код в GitHub
git push -u origin main
```

### 4. Протестируйте установщик

После того как код будет отправлен на GitHub, вы можете протестировать установщик:

#### Linux, macOS, WSL2, Termux:

```bash
curl -fsSL https://raw.githubusercontent.com/xuviga/hermes-unlocked/main/scripts/install.sh | bash
```

#### Windows (PowerShell):

```powershell
iex (irm https://raw.githubusercontent.com/xuviga/hermes-unlocked/main/scripts/install.ps1)
```

### 5. Проверьте установку

После завершения установки:

```bash
# Перезагрузите оболочку
source ~/.bashrc    # или: source ~/.zshrc

# Запустите Hermes Unlocked
hermes

# Проверьте версию
hermes version
```

## Дополнительные файлы для проверки

Следующие файлы также содержат ссылки на оригинальный репозиторий, но они могут не требовать изменений в зависимости от ваших потребностей:

- `.github/` - GitHub Actions и шаблоны (можно оставить как есть или удалить)
- `website/` - документация (можно оставить как есть или удалить)
- `RELEASE_*.md` - исторические заметки о релизах (можно оставить как есть или удалить)
- `nix/hermes-agent.nix` - Nix пакет (требует переименования в `hermes-unlocked.nix`)
- `optional-skills/` - опциональные скиллы (обычно не требуют изменений)

## Устранение неполадок

### Установщик не работает

1. Убедитесь, что вы заменили `xuviga` на ваше реальное имя пользователя GitHub (если нужно)
2. Проверьте, что репозиторий является публичным (если вы используете публичный установщик)
3. Проверьте URL в браузере: `https://github.com/xuviga/hermes-unlocked`

### Ошибки при установке

1. Убедитесь, что у вас установлены все необходимые зависимости:
   - Python 3.11+
   - Git
   - curl (для Linux/macOS)
   - PowerShell (для Windows)

2. Проверьте логи установки:
   - Linux/macOS: `~/.hermes/logs/agent.log`
   - Windows: `%LOCALAPPDATA%\hermes\logs\agent.log`

### Команда `hermes` не найдена

1. Убедитесь, что `~/.local/bin` (Linux/macOS) или соответствующая директория добавлена в PATH
2. Перезагрузите оболочку
3. Попробуйте запустить напрямую: `~/.local/bin/hermes`

## Следующие шаги

После успешной установки:

1. Запустите `hermes setup` для настройки API ключей
2. Выберите модель провайдера с помощью `hermes model`
3. Начните использовать Hermes Unlocked!

## Поддержка

Если у вас возникнут проблемы:

1. Проверьте логи в `~/.hermes/logs/`
2. Запустите `hermes doctor` для диагностики
3. Создайте issue в вашем репозитории на GitHub

## Лицензия

Hermes Unlocked основан на Hermes Agent от Nous Research и распространяется под лицензией MIT. См. файл [LICENSE](LICENSE) для деталей.
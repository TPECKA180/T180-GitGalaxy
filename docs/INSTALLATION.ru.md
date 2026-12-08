# Установка

1. В профильном репозитории создайте `.github/workflows/gitgalaxy.yml` по примеру из [QUICK_START.md](QUICK_START.md).
2. Укажите имя GitHub; в примере автоматически используется владелец профильного репозитория.
3. Откройте **Actions → Update GitHub Galaxy → Run workflow** и запустите workflow.
4. Добавьте в `README.md`: `![My GitHub Galaxy](./assets/gitgalaxy/galaxy.svg)`.
5. Workflow обновляет SVG ежедневно и не создаёт коммит, если файл не изменился.

Используйте стабильную ссылку `TPECKA180/T180-GitGalaxy@1.1.0` без префикса `v`. Для записи результата требуется `contents: write`. Публичные данные можно получать без персонального токена. T180 GitGalaxy 1.1.0 создаёт автономный SVG; экспорт GIF, PNG и MP4 не входит в эту версию.

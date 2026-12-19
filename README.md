# Свой доступ

- [Claude Code в VS Code](https://lionskiy.github.io/cloud-init-lab/claude.html) — карта зарубежного банка, номер и сервер той же страны, регион Google и вход в Claude.
- [Свой доступ к зарубежным ресурсам](https://lionskiy.github.io/cloud-init-lab/xray.html) — расчёт аренды, профиль Xray и подключение телефона через Happ.
- [Оплата и SMS](https://lionskiy.github.io/cloud-init-lab/payment.html) — расходы и требования к номеру.

Инструкции бесплатны. За услуги вы платите напрямую сервисам. Некоторые ссылки партнёрские, за них автор может получить комиссию.

Сервер не гарантирует защиту от блокировок. Для работы с Claude необходимо находиться в [поддерживаемом регионе](https://www.anthropic.com/legal/supported-regions).

## Сборка

Выполните `python3 publish.py` из корня проекта. Публичные страницы находятся в docs. Для проверки нужен Chrome и Playwright. Выполните `npm install --no-save --ignore-scripts playwright`, затем `node tests/pages.cjs`. Основная версия опубликована на GitHub Pages. [Зеркало GitLab](https://gitlab.com/voviuslionskiy/cloud-init-lab) · [Hugging Face](https://huggingface.co/spaces/Voviuslionskiy/cloud-init-lab).

# AGENTS.md — Бот у Telegram: надіслав номер посилки — бачиш, де вона

Завдання DevGuide: https://devguide.com.ua/practice/np-ttn-tracker-telegram-bot · starter v1.0.0 · категорія: automation

1. Спільні правила DevGuide (робота, перевірка, паспорт рішення, прев'ю, здача) — прочитай на початку,
   перед перевіркою і перед здачею:
   https://raw.githubusercontent.com/hukvadim/devguide-practice-standard/main/v1/AGENTS.md
   Якщо адреса недоступна: веди PROGRESS.md, наприкінці створи devguide/solution.json і
   devguide/media/preview.webp (справжній скриншот), не записуй секретів і приватних даних.
2. Вимоги цього завдання — README.md.
3. Перевірки для `checks` у devguide/solution.json (id → що перевірити):

- `format`: Приймає лише 14 цифр, неправильний формат не викликає API.
- `authorization`: Тільки дозволені навчальні номери для свого тестового користувача.
- `response`: Статус, місто, дата й сума показуються лише коли доступні.
- `errors`: Невідомий номер, відмова доступу, ліміт і помилка обробляються зрозуміло.
- `secrets`: Експорт не має токенів, ключів, реальних ТТН чи телефонів.
- `proof`: Є локальні тести й демонстрація, справжній бот не створено.

Паспорт: `task.slug` = `np-ttn-tracker-telegram-bot`, `task.version` = `1.0.0`.

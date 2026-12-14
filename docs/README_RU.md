# 🍌 Stardew Valley — BananaOS Edition v1.0 Lite

![Обложка](../assets/cover.png)

[English README](../README.md) · [Установка](INSTALL_RU.md) · [Авторы](CREDITS.md) · [История изменений](../CHANGELOG.md)

Неофициальная адаптация порта SV3DS 0.1.226 для Anbernic RG DS Plus под BananaOS / Peel 3DS. Проверена на консоли: запуск, русский язык, музыка, звуковые эффекты, сохранение и загрузка работают.

**В репозитории нет оригинальной игры, полного CIA, готового ROM и коммерческих игровых ресурсов. Для запуска необходима собственная лицензия Stardew Valley для ПК.**

## Возможности

- Локальная сборка `.3ds` для Peel 3DS.
- NameFix — настройка имени игрока, фермы и любимой вещи через `names.txt`.
- NoUpdate — отключение встроенной проверки обновлений.
- DSP AutoSetup — автоматическое создание служебного DSP-файла.
- Штатная конвертация ресурсов из вашей копии игры.

## Быстрый старт

Скачайте архив сборщика из **Releases** или используйте папку [builder](../builder/). Установите Python 3.9+, скачайте оригинальный CIA [SV3DS 0.1.226](https://github.com/gonzalo-araoz/SV3DS-releases/releases/tag/v0.1.226) и перетащите его на `build.bat`. Полученный ROM поместите в `roms/3ds/`. Папку Content из своей PC-версии Stardew Valley 1.6 поместите в `peel/save/Azahar/sdmc/3ds/sdv3ds/Content/`. Запустите игру и выполните конвертацию, включив звук.

[Подробная инструкция](INSTALL_RU.md) · [FAQ](FAQ.md)

## Ограничения

После сохранения выходите через меню Peel: штатный выход из игры может оставить чёрный экран. Полноценная экранная клавиатура не добавлена. Другие устройства не проверены.

## Авторство

Eric Barone (ConcernedApe) — оригинальная игра; Gonzalo Araoz (Gonza) — создание и разработка порта SV3DS; CrisPH7 — управление и тестирование; jsj9605222-ux — корейский перевод; **ezkirysha** — адаптация под BananaOS / Peel 3DS; ChatGPT (OpenAI) — техническая помощь.

[Оригинальный проект](https://github.com/gonzalo-araoz/SV3DS-releases) · [Релизы](https://github.com/gonzalo-araoz/SV3DS-releases/releases) · [Правовая информация](../DISCLAIMER.md)

# KitsuneMaskInstaller GUI

Минимальная чистая копия проекта для загрузки на GitHub.

## Что включено

- `kitsune_direct_install_gui.py` — основной GUI-установщик
- `kitsune_installer_gui.spec` — сборка через PyInstaller
- `requirements.txt` — Python-зависимости
- `assets/`, `lib/`, `res/p9.sh` — ресурсы, которые реально используются скриптом
- `platform-tools/` — bundled ADB для self-contained запуска
- `26.4-kitsune.apk`, `so2`, `dfdf.png`, `dfdf.ico` — runtime/build ресурсы

## Сборка

```powershell
pip install -r requirements.txt
pyinstaller --noconfirm kitsune_installer_gui.spec
```

Готовый `exe` появится в папке `dist/`.

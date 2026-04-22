# -*- mode: python ; coding: utf-8 -*-

import os

block_cipher = None

# Collect all assets and resources
project_dir = SPECPATH

added_files = [
    (os.path.join(project_dir, 'assets'), 'assets'),
    (os.path.join(project_dir, 'res'), 'res'),
    (os.path.join(project_dir, 'lib'), 'lib'),
    (os.path.join(project_dir, 'so2'), '.'),
    (os.path.join(project_dir, '26.4-kitsune.apk'), '.'),
    (os.path.join(project_dir, 'dfdf.png'), '.'),
]
# Add platform-tools if available (for bundled adb)
if os.path.exists(os.path.join(project_dir, 'platform-tools')):
    added_files.append((os.path.join(project_dir, 'platform-tools'), 'platform-tools'))

a = Analysis(
    ['kitsune_direct_install_gui.py'],
    pathex=[],
    binaries=[],
    datas=added_files,
    hiddenimports=[
        'telethon',
        'telethon.sync',
        'telethon.sessions',
        'ssl',
        '_ssl',
        'asyncio',
        'sqlite3',
        'subprocess',
        'ctypes',
        'ctypes.wintypes',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='KitsuneMaskInstaller_GUI',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # No console window (GUI mode)
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=os.path.join(project_dir, 'dfdf.ico'),
    uac_admin=True,  # Request administrator privileges
)

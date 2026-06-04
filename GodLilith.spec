# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['GodLilith.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[
        'sounddevice', 
        'speech_recognition', 
        'scipy.io.wavfile', 
        'pyttsx3', 
        'pyttsx3.drivers',
        'pyttsx3.drivers.sapi5',
        'pyautogui', 
        'pytesseract', 
        'PIL', 
        'openai'
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='GodLilith',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True, # Definido como True para você conseguir visualizar a transcrição do áudio ("Você:") e os retornos ("Lilith:") no terminal.
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

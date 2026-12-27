# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['suq_multitool_lite.py'],
    pathex=[],
    binaries=[],
    datas=[('app.png', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
    'PIL', 'pystray', 'Cryptodome', 'Crypto', 'websockets', 'httpx', 'anyio',
    'unittest', 'pydoc_data', 'distutils', 'setuptools', 'pip', 'sqlite3',
    'xmlrpc', 'lib2to3', 'tkinter.test',
],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='suq_multitool_lite',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['app.ico'],
)


coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    name='suq_multitool_lite',
)

# -*- mode: python ; coding: utf-8 -*-
import os
import sys

block_cipher = None

# 获取虚拟环境的site-packages路径
venv_site_packages = os.path.join(os.path.dirname(os.path.abspath(SPEC)), '.venv', 'Lib', 'site-packages')

# 自定义数据文件
datas = [
    ('config', 'config'),
    ('core', 'core'),
    ('ui', 'ui'),
]

# 隐藏导入
hiddenimports = [
    'win32com',
    'win32com.client',
    'win32com.server',
    'pythoncom',
    'pandas',
    'openpyxl',
    'openpyxl.utils',
    'openpyxl.workbook',
    'openpyxl.worksheet',
    'openpyxl.cell',
    'openpyxl.styles',
    'openpyxl.chart',
    'openpyxl.drawing',
    'openpyxl.image',
    'numpy',
    'selenium',
    'selenium.webdriver',
    'selenium.webdriver.edge.service',
    'selenium.webdriver.edge.options',
    'xlwings',
]

a = Analysis(
    ['main.py'],
    pathex=[venv_site_packages],  # 使用虚拟环境的site-packages路径
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=['gen_py'],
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
    name='验收测试报告生成工具_V2.3',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # 设为True以便调试
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='Logo.ico',
)


import sys, site
print("EXE:"+sys.executable)
try:
    print("SITE_PACKAGES:")
    for p in site.getsitepackages():
        print(p)
except Exception as e:
    print("site.getsitepackages error:", e)

try:
    import pandas as pd
    print('PANDAS_OK:', pd.__version__)
except Exception as e:
    print('PANDAS_IMPORT_ERROR:', e)

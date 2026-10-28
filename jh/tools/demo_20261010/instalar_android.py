import os, sys
from pathlib import Path
sys.path.insert(0, '/home/gerardo/renpy-8.5.3-sdk/rapt/buildlib')
from rapt import install_sdk, interface

class Autorizada(interface.Interface):
    def terms(self, url, prompt):
        print('Términos del SDK autorizados por Gerardo el 10-10-2026:', url, flush=True)

i = Autorizada()
install_sdk.check_java(i)
install_sdk.unpack_sdk(i)
install_sdk.get_packages(i)

#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import argparse
import json
import textwrap

# version guard
if sys.version_info[0] < 3:
    sys.stderr.write("[-] Python 2 is not supported. Please use Python 3.\n")
    sys.exit(1)

from urllib.parse import urlparse

from jiraffe import __version__
from jiraffe.style import Style
from jiraffe.http import HttpClient
from jiraffe.exploits import load_exploits
from jiraffe.recons import load_recon_modules
from jiraffe.common import (
    isjira,
    getversion,
    uparse,
    get_deployment_type,
    host_info,
    color_severity
)
from jiraffe.compat import is_compatible
from jiraffe.enums import Severity


BANNER = Style.GREEN(textwrap.dedent(rf'''
                                                                           /)/)
                                                                          ( ..\   
      ___  __      _______        __       _______   _______   _______    /'-._)
     |   ||  \    /       \      /  \     /       | /       | /       |  /#/ v{__version__}
     ||  |||  |  |:        |    /    \   (: ______)(: ______)(: ______) /#/  @03C0
     |:  ||:  |  |_____/   )   /  /\  \   \/    |   \/    |   \/    |   
  ___|  / |.  |   //      /   // '__'  \  // ___)   // ___)   // ___)_   
 /  :|_/ )/\  |\ |:  __   \  /   /  \\  \(:  (     (:  (     (:       |
(_______/(__\_|_)|__|  \___)(___/    \___)\__/      \__/      \_______)
'''))
BANNER = BANNER.replace(f"v{__version__}", Style.CYAN(f"v{__version__}") + Style.GREEN("", reset=False))
BANNER = BANNER.replace("@03C0", Style.ORANGE("@03C0") + Style.GREEN("", reset=False))
ALL_EXPLOITS = load_exploits()
ALL_RECONS = load_recon_modules()

def validate_target(url: str) -> bool:
    pass

def list_exploits():
    pass

def build_module_list(exploits, recons):
    pass

def interactive_module_menu(modules):
    pass

def main():
    pass

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(Style.RED("Interrupted."))
        sys.exit(0) # http://tldp.org/LDP/abs/html/exitcodes.html#EXITCODESREF

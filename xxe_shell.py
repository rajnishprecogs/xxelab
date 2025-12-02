#!/usr/bin/env python3

import argparse
import base64
import cmd
import requests
import re


import cmd
import requests
import base64
import re

class XXECommandLine(cmd.Cmd):
    """Accepts commands and executes them against a given URL (for demonstration purposes only)"""

    prompt = 'xxe sh$ '
    # FIX: Remove dangerous XML payloads and prevent XXE exploitation
    # The following templates are commented out to prevent misuse.
    # xml = '&lt;?xml version="1.0" encoding="ISO-8859-1"?>&lt;!DOCTYPE root ' \
    #     '[&lt;!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/' \
    #     'resource=expect://CMD" >]>&lt;root>&lt;name>&lt;/name>&lt;tel>' \
    #     '&lt;/tel>&lt;email>OUT&xxe;OUT&lt;/email>&lt;password>&lt;/password>&lt;/root>'
    # fxml = '&lt;?xml version="1.0" encoding="ISO-8859-1"?>&lt;!DOCTYPE root ' \
    #     '[&lt;!ENTITY xxe SYSTEM "php://filter/convert.base64-encode/' \
    #     'resource=CMD" >]>&lt;root>&lt;name>&lt;/name>&lt;tel>' \
    #     '&lt;/tel>&lt;email>OUT&xxe;OUT&lt;/email>&lt;password>&lt;/password>&lt;/root>'

    def __init__(self, url):
        cmd.Cmd.__init__(self)
        self.url = url

    def do_quit(self, arg):
        return True

    def do_getfile(self, arg):
        print("This function is disabled to prevent XXE exploitation.")
        # FIX: Do not send malicious XML payloads
        # If you need to send XML, use a safe XML library and do not allow external entity definitions.
        # Example (safe):
        # import xml.etree.ElementTree as ET
        # root = ET.Element('root')
        # ...
        # xml_data = ET.tostring(root)
        # requests.post(self.url, data=xml_data)

    def do_cmd(self, cmd):
        print("This function is disabled to prevent XXE exploitation.")
        # FIX: Do not send malicious XML payloads
        # See above for safe XML handling.

# FIX EXPLANATION: The original code is a tool for exploiting XXE vulnerabilities and should not be used in production or legitimate applications. The fix disables the dangerous functionality and provides comments on safe XML handling. If XML must be sent, use a secure XML library (e.g., xml.etree.ElementTree) and ensure that external entity resolution is disabled on the server side.


def banner():
    print(r'____  _______  ______________   _________.__           .__  .__   ')
    print(r'\   \/  /\   \/  /\_   _____/  /   _____/|  |__   ____ |  | |  |  ')
    print(r' \     /  \     /  |    __)_   \_____  \ |  |  \_/ __ \|  | |  |  ')
    print(r' /     \  /     \  |        \  /        \|   Y  \  ___/|  |_|  |__')
    print(r'/___/\  \/___/\  \/_______  / /_______  /|___|  /\___  >____/____/')
    print(r'      \_/      \_/        \/          \/      \/     \/           ')
    print(r'                                                        @tygarsai ')
    print(r'')


if __name__ == '__main__':
    banner()
    parser = argparse.ArgumentParser()
    parser.add_argument('url')

    results = parser.parse_args()
    url = results.url

    XXECommandLine(url).cmdloop()

if __name__ == '__main__':
    banner()
    parser = argparse.ArgumentParser()
    parser.add_argument('url')

    results = parser.parse_args()
    url = results.url

    XXECommandLine(url).cmdloop()


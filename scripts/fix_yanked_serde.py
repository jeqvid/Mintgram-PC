"""Work around serde 1.0.229 being yanked from crates.io.

Telegram Desktop 7.5.1 builds wallet-engine, which pins serde = "=1.0.229".
That version was yanked, so cargo refuses to resolve it for the freshly made
tdesktop_rust crate. This adds a step to the tdesktop_rust stage of
prepare.py that moves the pin to 1.0.230 before wallet-engine is added.

Usage: fix_yanked_serde.py <path to Telegram/build/prepare/prepare.py>
"""
import re
import sys

FIX = ("    powershell -NoProfile -Command \"(Get-Content ..\\\\wallet-engine\\\\Cargo.toml)"
       " -replace '=1.0.229', '=1.0.230'"
       " | Set-Content ..\\\\wallet-engine\\\\Cargo.toml\"")


def main(path):
    with open(path, 'rb') as f:
        data = f.read().decode('utf-8')
    if "'=1.0.230'" in data:
        print('Already fixed.')
        return
    pattern = re.compile(r'^(    cargo add --path \.\.\\\\wallet-engine)(\r?\n)', re.M)
    match = pattern.search(data)
    if not match:
        sys.exit('Could not find the wallet-engine cargo add line.')
    newline = match.group(2)
    data = data[:match.start()] + FIX + newline + data[match.start():]
    with open(path, 'wb') as f:
        f.write(data.encode('utf-8'))
    print('Moved the wallet-engine serde pin to 1.0.230.')


if __name__ == '__main__':
    main(sys.argv[1])

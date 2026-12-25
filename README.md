# simple-notepad
A simple notepad that does what you think it does, and nothing else.
No AI bullshit. Just a simple notepad.



## Features
- Replace
- Find
- Undo and Redo
- Save and Open
- Exit
- the text editor itself



## Prerequesties

To compile this project yourself, download the app.py file and compile it as an executable for your platform.
Required tools and programs:
- Python
- PyInstaller

How to compile on Windows

run this inside the same folder where app.py is located:
``` 
pip install pyinstaller
pyinstaller --onefile --windowed notepad.py
```
How to compile on Mac:
```
pip install pyinstaller
pyinstaller --windowed notepad.py
```
How to compile on Linux (you will also need AppImageTool for this, because we are compiling this as an AppImage):
```
pip install pyinstaller
pyinstaller --onedir --windowed notepad.py
mkdir -p Notepad.AppDir/usr/bin
cp -r dist/notepad Notepad.AppDir/usr/bin/
nano Notepad.AppDir/AppRun
```
In the GNU Nano menu, paste this:
```
#!/bin/bash
HERE="$(dirname "$(readlink -f "$0")")"
exec "$HERE/usr/bin/notepad/notepad" "$@"
```
(save with Ctrl+O, Enter, Ctrl+X)

Now run:
```
chmod +x Notepad.AppDir/AppRun
nano Notepad.AppDir/notepad.desktop
```
In GNU Nano, paste:
```
[Desktop Entry]
Name=simple-notepad
Exec=AppRun
Icon=accessories-text-editor
Type=Application
Categories=Utility;TextEditor;
Terminal=false
```
(save with Ctrl+O, Enter, Ctrl+X)
Now run, in the same directory:
```
wget https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage
chmod +x appimagetool-x86_64.AppImage
ARCH=x86_64 ./appimagetool-x86_64.AppImage Notepad.AppDir
chmod +x simple-notepad-x86_64.AppImage
./simple-notepad-x86_64.AppImage
```

## Licensing
This program is licensed under the GNU General Public License, which allows you to to copy, inspect, change and redistribute my code, but you will need to credit me, but you will need to redistribute it with the same license, and you aren't allowed to add extra restrictions (like NDAs). I am also not legally responsible for anyone that gets infected by a third-party's modified version of my code. You also need to keep the license text and copyright notices present.

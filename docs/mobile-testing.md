# Mobile browser checks

Use a separate Python 3.11 environment for these tests. From the repository root, run:

```sh
python3.11 -m venv tests/mobile/.venv
. tests/mobile/.venv/bin/activate
python -m pip install -r tests/mobile/requirements.txt
python -m playwright install chromium webkit
python -m pytest -v tests/mobile/browser_checks.py
```

On Linux, use `python -m playwright install --with-deps chromium webkit` if
the system libraries for the browsers are missing. To run a single profile,
append `-k Pixel` or `-k iPhone` to the pytest command. The explicit filename
keeps browser downloads optional for the regular test suite.

Playwright uses Pixel 5 settings in Chromium and iPhone 13 settings in WebKit.
Each case starts with fresh browser storage. A temporary Flask server on
loopback renders the public templates and serves the real static files and
service worker. It blocks external assets and needs no app credentials or
database. Authentication, third-party scripts and production routing are
outside this fixture.

The tests check for horizontal overflow, the primary button's size and
position, the manifest's launch settings, the actual sizes of the home
screen icons, and offline navigation. Going offline should update the
status, keep the cached thanks page available and show the fallback for a
previously unvisited URL.

## Check installation on a phone

Browser emulation cannot verify the operating system's install UI. On an
HTTPS test deployment, start with cleared site data and open the home page
while online.

1. On Android, use Chrome's menu to install the app or add it to the home
   screen. On iOS, use Safari's Share menu and choose Add to Home Screen.
   Select the web app option if offered.
2. Check the icon and title, launch from the icon and confirm that the
   home page opens in its own window. Rotate the device and check that the
   main buttons remain readable and reachable.
3. After the first online load, enable airplane mode and turn off Wi-Fi.
   Reopen the app and check that the home page loads and shows Offline.
   Reconnect and check that the status changes to Online.

For a failure, record the device, OS and browser versions, orientation,
steps and the observed result. Remove private information from screenshots.

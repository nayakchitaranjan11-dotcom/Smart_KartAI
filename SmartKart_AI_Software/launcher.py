"""SmartKart AI - one-click launcher (cross-platform, standard library only).

What it does, in order (everything automatic):
  1. creates a private virtual environment (.venv) next to this file
  2. installs the required packages (offline from installer_wheels/, else from the internet)
  3. prepares the database (migrate; loads demo data if the database is empty)
  4. starts the website on a free port and opens it in the default browser
Press Ctrl+C (or close the window) to stop the website.
"""
import os
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
APP = os.path.join(HERE, "SmartKartAI")
VENV = os.path.join(HERE, ".venv")
WHEELS = os.path.join(HERE, "installer_wheels")
REQ = os.path.join(APP, "requirements.txt")
MARK = os.path.join(VENV, ".smartkart_installed")
LOG = os.path.join(HERE, "launcher_log.txt")
IS_WIN = os.name == "nt"
VPY = os.path.join(VENV, "Scripts" if IS_WIN else "bin", "python.exe" if IS_WIN else "python")


def say(msg=""):
    print(msg, flush=True)


def fail(msg):
    say("\n" + "=" * 62)
    say("  COULD NOT START SMARTKART AI")
    say("=" * 62)
    say(msg)
    say("\nDetails were saved to: " + LOG)
    sys.exit(1)


def run(cmd, what, cwd=None, quiet=True):
    """Run a command, append its output to the log, return True on success."""
    with open(LOG, "a", encoding="utf-8", errors="replace") as log:
        log.write("\n$ " + " ".join(cmd) + "\n")
        log.flush()
        p = subprocess.run(cmd, cwd=cwd or APP, stdout=log if quiet else None,
                           stderr=subprocess.STDOUT if quiet else None)
    return p.returncode == 0


def main():
    open(LOG, "w").close()
    say("=" * 62)
    say("   SmartKart AI  -  starting (first start takes 1-3 minutes)")
    say("=" * 62)
    if sys.version_info < (3, 10):
        fail("Python 3.10 or newer is needed. You have %s.\nInstall Python 3.12 from https://www.python.org/downloads/ "
             "(tick 'Add python.exe to PATH') and run this again." % sys.version.split()[0])
    if not os.path.exists(os.path.join(APP, "manage.py")):
        fail("The SmartKartAI folder was not found next to this file.\nPlease extract the whole ZIP first "
             "(Right-click > Extract All) and run again from the extracted folder.")

    # 1. virtual environment
    if not os.path.exists(VPY):
        say("[1/4] Creating private Python environment ...")
        if not run([sys.executable, "-m", "venv", VENV], "venv"):
            fail("Could not create the Python environment (python 'venv' module missing).\n"
                 "On Linux run:  sudo apt install python3-venv   then start again.")
    else:
        say("[1/4] Python environment ready.")

    # 2. packages
    if not os.path.exists(MARK):
        say("[2/4] Installing required packages ...")
        base = [VPY, "-m", "pip", "install", "--disable-pip-version-check", "-r", REQ]
        ok = os.path.isdir(WHEELS) and run(base + ["--no-index", "--find-links", WHEELS], "offline install")
        if ok:
            say("      installed from the bundled offline files.")
        else:
            say("      offline files not usable, downloading (internet needed) ...")
            run([VPY, "-m", "pip", "install", "--disable-pip-version-check", "--upgrade", "pip"], "pip")
            if not run(base, "online install"):
                fail("Packages could not be installed.\nConnect to the internet once and run this again.")
        open(MARK, "w").write("ok")
    else:
        say("[2/4] Packages already installed.")

    # 3. database
    say("[3/4] Preparing database ...")
    if not run([VPY, "manage.py", "migrate", "--noinput"], "migrate"):
        fail("Database preparation failed.")
    check = ("import django,os;os.environ['DJANGO_SETTINGS_MODULE']='smartkart.settings';django.setup();"
             "from apps.catalogue.models import Product;print(Product.objects.count())")
    out = subprocess.run([VPY, "-c", check], cwd=APP, capture_output=True, text=True)
    count = out.stdout.strip().splitlines()[-1] if out.stdout.strip() else "0"
    if count == "0":
        say("      loading demo products, users and orders ...")
        if not run([VPY, "manage.py", "seed_data"], "seed"):
            fail("Loading demo data failed.")

    # 4. start
    port = free_port(8000)
    url = "http://127.0.0.1:%d/" % port
    say("[4/4] Starting website ...")
    say("")
    say("   SmartKart AI is running at:  " + url)
    say("   Demo logins (password: password123):")
    say("      customer  = shopping website      admin  = admin panel")
    say("      delivery  = delivery partner")
    say("")
    say("   Keep this window open. Press Ctrl+C to stop.")
    threading.Thread(target=open_when_ready, args=(url,), daemon=True).start()
    try:
        subprocess.run([VPY, "manage.py", "runserver", "127.0.0.1:%d" % port, "--noreload"], cwd=APP)
    except KeyboardInterrupt:
        pass
    say("\nSmartKart AI stopped. Goodbye!")


def free_port(start):
    import socket
    for port in range(start, start + 50):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return start


def open_when_ready(url):
    for _ in range(60):
        try:
            urllib.request.urlopen(url, timeout=2)
            break
        except Exception:
            time.sleep(1)
    webbrowser.open(url)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass

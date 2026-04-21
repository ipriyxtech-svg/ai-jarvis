import os
import subprocess
import webbrowser


def run(cmd):
    try:
        subprocess.Popen(cmd)
        return True, ""
    except Exception as e:
        return False, str(e)


def run_action(command, text):
    t = text.lower()

    # 🔥 OPEN ANYTHING
    if command == "_generic_open":
        target = t.replace("open", "").strip()

        # website
        if "." in target:
            webbrowser.open(f"https://{target}")
            return True, ""

        # try system app
        try:
            os.startfile(target)
            return True, ""
        except:
            webbrowser.open(f"https://www.google.com/search?q={target}")
            return True, ""

    # 🔥 CLOSE ANYTHING
    if command == "_generic_close":
        name = t.replace("close", "").strip().replace(" ", "") + ".exe"
        return run(["taskkill", "/IM", name, "/F"])

    # 🔥 BASIC COMMANDS
    if command == "open_notepad":
        return run(["notepad"])

    if command == "open_calc":
        return run(["calc"])

    if command == "shutdown":
        return run(["shutdown", "/s", "/t", "0"])

    if command == "restart":
        return run(["shutdown", "/r", "/t", "0"])

    return False, "Unknown"
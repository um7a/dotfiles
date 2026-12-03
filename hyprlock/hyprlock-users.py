#!/usr/bin/python3
"""Launch Hyprlock with buttons for local user sessions and the GDM greeter."""

import argparse
import base64
import html
import json
import os
import pwd
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile


def loginctl(*arguments):
    return subprocess.check_output(
        ["loginctl", "--no-pager", "--no-ask-password", *arguments],
        text=True,
        timeout=3,
        stderr=subprocess.PIPE,
    )


def session_properties(session_id):
    output = loginctl(
        "show-session", session_id,
        "--property=Seat", "--property=Type", "--property=Class",
        "--property=Remote", "--property=State",
    )
    return dict(line.split("=", 1) for line in output.splitlines() if "=" in line)


def running_users():
    try:
        current = session_properties(os.environ.get("XDG_SESSION_ID", "self"))
        seat = current.get("Seat")
        if not seat:
            raise ValueError("the current session has no local seat")
        sessions = json.loads(loginctl("list-sessions", "--json=short"))
        users = {}
        for session in sorted(sessions, key=lambda item: (item["user"], item["session"])):
            uid = session["uid"]
            if (
                uid == os.getuid()
                or uid in users
                or session["seat"] != seat
                or session["class"] != "user"
            ):
                continue
            try:
                properties = session_properties(session["session"])
            except (OSError, subprocess.SubprocessError):
                # A session may disappear between listing and inspecting it.
                continue
            if (
                properties.get("Seat") == seat
                and properties.get("Type") in ("wayland", "x11")
                and properties.get("Class") == "user"
                and properties.get("Remote") == "no"
                and properties.get("State") in ("active", "online")
            ):
                users[uid] = (session["user"], session["session"])
        return list(users.values())
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f"hyprlock-users: cannot list user sessions: {error}", file=sys.stderr)
        return []


def button_state(arguments):
    users = running_users()[:arguments.capacity]
    if len(users) != arguments.layout:
        return None
    if arguments.slot == len(users):
        return ("Other user", None)
    if 0 <= arguments.slot < len(users):
        return users[arguments.slot]
    return None


def button_config(users, blank_image):
    script = ["/usr/bin/python3", str(Path(__file__).resolve())]
    shells = {
        line.strip()
        for line in Path("/etc/shells").read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }
    account_uids = {
        account.pw_uid
        for account in pwd.getpwall()
        if account.pw_uid not in (0, os.getuid()) and account.pw_shell in shells
    }
    capacity = max(len(users), len(account_uids))
    # Reserve centered layouts for accounts that may log in after locking.
    layouts = [
        (count, slot)
        for count in range(capacity + 1)
        for slot in range(count + 1)
    ]
    spacing = 128
    widgets = []
    for count, slot in layouts:
        arguments = [
            *script, "--capacity", str(capacity),
            "--layout", str(count), "--slot", str(slot),
        ]
        command = shlex.join([*arguments, "--activate-button"])
        text = "cmd[update:1000] " + shlex.join([*arguments, "--button-label"])
        x = (slot - count / 2) * spacing
        widgets.append(f"""
shape {{
    monitor =
    size = 64, 64
    color = rgba(00000000)
    rounding = -1
    border_size = 0
    border_color = rgba(58c4aaff)
    position = {x:g}, 144
    halign = center
    valign = bottom
    onclick = {command}
}}

label {{
    monitor =
    text = {text}
    font_size = 14
    font_family = sans-serif
    color = rgba(eeeeeeff)
    position = {x:g}, 112
    halign = center
    valign = bottom
    zindex = 1
    onclick = {command}
}}
""")
        if slot == count:
            icon = Path(__file__).resolve().with_name("other-user.png")
            image = icon if count == len(users) else blank_image
            reload_command = shlex.join([
                *arguments, "--button-image", "--blank-image", str(blank_image),
            ])
            widgets.append(f"""
image {{
    monitor =
    path = {image}
    reload_time = 1
    reload_cmd = {reload_command}
    size = 40
    rounding = 0
    border_size = 0
    position = {x:g}, 156
    halign = center
    valign = bottom
    zindex = 1
}}
""")
    return "".join(widgets)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--greeter", action="store_true", help="Open GDM")
    actions.add_argument("--session-label", metavar="ID", help="Print a live session label")
    actions.add_argument("--activate", metavar="ID", help="Activate a live user session")
    actions.add_argument("--button-label", action="store_true", help="Print a layout label")
    actions.add_argument("--button-image", action="store_true", help="Print a layout icon path")
    actions.add_argument("--activate-button", action="store_true", help="Activate a visible button")
    parser.add_argument("--capacity", type=int, default=0)
    parser.add_argument("--layout", type=int, default=0)
    parser.add_argument("--slot", type=int, default=0)
    parser.add_argument("--blank-image", type=Path)
    arguments = parser.parse_args()
    if arguments.button_image and arguments.blank_image is None:
        parser.error("--button-image requires --blank-image")
    if arguments.button_label or arguments.button_image or arguments.activate_button:
        button = button_state(arguments)
        if arguments.button_label:
            name = button[0] if button is not None else " "
            print(f"<span>{html.escape(name)}</span>")
            return 0
        if arguments.button_image:
            icon = Path(__file__).resolve().with_name("other-user.png")
            print(icon if button is not None and button[1] is None else arguments.blank_image)
            return 0
        if button is None:
            return 0
        if button[1] is not None:
            return subprocess.call(["loginctl", "--no-ask-password", "activate", button[1]])
        arguments.greeter = True
    if arguments.session_label is not None:
        name = next(
            (name for name, session_id in running_users() if session_id == arguments.session_label),
            " ",
        )
        print(f"<span>{html.escape(name)}</span>")
        return 0
    if arguments.activate is not None:
        if any(session_id == arguments.activate for _, session_id in running_users()):
            return subprocess.call([
                "loginctl", "--no-ask-password", "activate", arguments.activate,
            ])
        return 0
    if arguments.greeter:
        import gi

        gi.require_version("Gdm", "1.0")
        from gi.repository import Gdm

        return 0 if Gdm.goto_login_session_sync(None) else 1

    base = Path(__file__).resolve().with_name("hyprlock.conf")
    with tempfile.TemporaryDirectory(prefix="hyprlock-users-") as directory:
        blank_image = Path(directory) / "blank.png"
        # SVG placeholders require a rendering size Hyprlock does not supply.
        blank_image.write_bytes(
            base64.b64decode(
                "iVBORw0KGgoAAAANSUhEUgAAACgAAAAoCAYAAACM/rhtAAAAHElEQVR4"
                "nO3BAQEAAACCIP+vbkhAAQAAAAAAfBoZKAABYJ0ZdgAAAABJRU5ErkJggg=="
            )
        )
        widgets = button_config(running_users(), blank_image)
        config = Path(directory) / "hyprlock.conf"
        config.write_text(f"source = {base}\n{widgets}")
        return subprocess.call(["hyprlock", "--config", str(config)])


if __name__ == "__main__":
    sys.exit(main())

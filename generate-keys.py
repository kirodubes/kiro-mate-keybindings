"""Generate the dconf keyfile and both keybindings.txt copies for kiro-mate-keybindings.

Run from the repo root: python3 generate-keys.py
"""
import sys

LOCK = "mate-screensaver-command -l"
# plain `caja` opens no window: caja already runs, it draws the desktop. It needs a folder.
FILES = 'sh -c "exec caja ~"'
# without the Kiro tools (installer, Extras page) MATE's own logout window
LOGOUT = 'sh -c "command -v archlinux-logout >/dev/null && exec archlinux-logout; exec mate-session-save --logout-dialog"'
CLOSE = 'sh -c "sleep 0.3; xdotool key --clearmodifiers alt+F4"'
# section, label, command, binding
KEYS = [
    (1, "Terminal", "alacritty", "<Super>Return"),
    (1, "Terminal", "alacritty", "<Super>t"),
    (1, "Terminal", "alacritty", "<Primary><Alt>Return"),
    (1, "Terminal", "alacritty", "<Primary><Alt>t"),
    (1, "File manager", FILES, "<Super><Shift>Return"),
    (1, "File manager", FILES, "<Super><Shift>f"),
    (1, "File manager", FILES, "<Super>F8"),
    (1, "Browser (Vivaldi)", "vivaldi-stable", "<Super><Shift>b"),
    (1, "Editor (VS Code)", "code", "<Super><Shift>n"),
    (1, "Editor (VS Code)", "code", "<Super>e"),
    (1, "Browser (Vivaldi)", "vivaldi-stable", "<Super>F1"),
    (1, "Editor (VS Code)", "code", "<Super>F2"),
    (1, "Spotify", "spotify", "<Super><Shift>m"),
    (1, "Spotify", "spotify", "<Super>F10"),
    (1, "Inkscape", "inkscape", "<Super>F3"),
    (1, "GIMP", "gimp", "<Super>F4"),
    (1, "Meld", "meld", "<Super>F5"),
    (1, "VLC", "vlc", "<Super>F6"),
    (1, "VirtualBox", "virtualbox", "<Super>F7"),
    (1, "Virt-manager", "virt-manager", "<Super>F9"),
    (1, "Vivaldi", "vivaldi-stable", "<Primary><Alt>v"),
    (1, "Firefox", "firefox", "<Primary><Alt>f"),
    (1, "Brave", "brave --password-store=basic", "<Primary><Alt>b"),
    (1, "Chromium", "chromium -no-default-browser-check", "<Primary><Alt>c"),
    (1, "Chromium", "chromium -no-default-browser-check", "<Primary><Alt>g"),
    (1, "Opera", "opera", "<Primary><Alt>o"),
    (1, "btop (system monitor)", "alacritty -e btop", "<Primary><Alt>End"),
    (1, "Task manager", "mate-system-monitor", "<Primary><Shift>Escape"),
    (1, "ArchLinux Tweak Tool", "archlinux-tweak-tool", "<Primary><Alt>e"),
    (1, "Alacritty Tweak Tool", "alacritty-tweak-tool", "<Primary><Alt>a"),
    (1, "Fish Tweak Tool", "fish-tweak-tool", "<Primary><Alt>s"),
    (1, "Fastfetch Tweak Tool", "fastfetch-tweak-tool", "<Primary><Alt>z"),
    (1, "Pamac", "pamac-manager", "<Primary><Alt>p"),
    (1, "Kiro ISO Builder", "kiro-iso-builder", "<Primary><Alt>i"),
    (1, "Mintstick (ISO writer)", "mintstick -m iso", "<Primary><Alt>m"),
    (1, "AI agent (claude)", "alacritty -e claude", "<Super><Primary><Shift>a"),
    (1, "Terminal", "alacritty", "<Super>KP_Enter"),
    (1, "File manager", FILES, "<Super><Shift>KP_Enter"),
    (1, "Terminal", "alacritty", "F12"),
    (1, "Alacritty Tweak Tool", "alacritty-tweak-tool", "<Primary><Alt>q"),
    (1, "Fastfetch Tweak Tool", "fastfetch-tweak-tool", "<Primary><Alt>w"),
    (1, "Mintstick (ISO writer)", "mintstick -m iso", "<Primary><Alt>comma"),
    (1, "Kill a window (xkill)", "xkill", "<Super><Shift>Escape"),
    (1, "Screenshot (MATE)", "mate-screenshot -i", "<Primary>Print"),
    (1, "Screenshot (gnome-screenshot)", "gnome-screenshot -i", "<Primary><Shift>Print"),
    (1, "Screenshot (flameshot)", "flameshot gui", "<Super><Primary>Print"),
    # marco takes one close key (alt + F4): super + q sends it to the active window. The pause lets MATE's own
    # grab of super + q end first, else marco never sees the alt + F4 (tested on a Belgian-layout box)
    (2, "Close window", CLOSE, "<Super>q"),
    (2, "Close window", CLOSE, "<Super><Shift>q"),
    (6, "Pavucontrol", "pavucontrol", "<Primary><Alt>u"),
    (6, "Pavucontrol", "pavucontrol", "<Super><Primary>a"),
    (6, "Variety next wallpaper", "variety -n", "<Super><Alt>n"),
    (6, "Variety previous wallpaper", "variety -p", "<Super><Alt>p"),
    (6, "Variety favorite wallpaper", "variety -f", "<Super><Alt>f"),
    # alt + n / p / f / t as on ohmychadwm
    (6, "Variety next wallpaper", "variety -n", "<Alt>n"),
    (6, "Variety previous wallpaper", "variety -p", "<Alt>p"),
    (6, "Variety favorite wallpaper", "variety -f", "<Alt>f"),
    (6, "Variety trash wallpaper", "variety -t", "<Alt>t"),
    (6, "Pavucontrol", "pavucontrol", "<Super>v"),
    (6, "Variety previous wallpaper", "variety -p", "<Alt>Left"),
    (6, "Variety next wallpaper", "variety -n", "<Alt>Right"),
    (6, "Variety pause / resume", "variety --toggle-pause", "<Alt>Up"),
    (6, "Variety resume", "variety --resume", "<Alt>Down"),
    (6, "Variety wallpaper selector", "variety --selector", "<Super><Primary>space"),
    (8, "Lock screen", LOCK, "<Super><Primary>l"),
    (8, "Logout menu", LOGOUT, "<Super>x"),
    (8, "Logout menu", LOGOUT, "<Primary><Alt>k"),
    (8, "Show keybindings", "kiro-keybindings", "<Super><Primary>s"),
    (8, "Show keybindings", "kiro-keybindings", "<Super>k"),
    # the same key on every Kiro desktop (Erik, 2026-12-20); opens Premium when installed
    (1, "Gaming Tweak Tool", "gaming-tweak-tool", "<Super><Primary><Shift>g"),
    (1, "Virtual Machine Tweak Tool", "virtual-machine-tweak-tool", "<Super><Primary><Shift>v"),
]
BASE = "/org/mate/desktop/keybindings/"
SECTIONS = {1: "1. Applications & Launchers", 2: "2. Window Management", 6: "6. Multimedia & Hardware",
            8: "8. System & Session"}


def human(b):
    out = b.replace("<Super>", "super + ").replace("<Primary>", "ctrl + ").replace("<Alt>", "alt + ")
    return out.replace("<Shift>", "shift + ")


def keyfile():
    lines = ["# kiro-mate-keybindings: Kiro keys as MATE custom shortcuts (system defaults).",
             "# Generated from one list with keybindings.txt; mate-settings-daemon reads every folder under",
             "# /org/mate/desktop/keybindings/. A shortcut the user changes in Keyboard Shortcuts wins over these.", ""]
    for n, (_, label, cmd, bind) in enumerate(KEYS, 1):
        lines += [f"[{BASE[1:]}kiro-{n:02d}]", f"name='Kiro: {label}'", f"action='{cmd}'",
                  f"binding='{bind.replace('<Super>', '<Mod4>')}'", ""]
    return "\n".join(lines)


def sheet():
    out = ["#" * 79, "#  KEYBINDINGS — MATE",
           "#  Source: /etc/dconf/db/local.d/50-kiro-mate-keybindings (kiro-mate-keybindings)",
           "#  Generated: 2026.12.06",
           "#  Kiro keys added as MATE custom shortcuts. MATE's own keys are listed at the end.",
           "#  Changed yours in Keyboard Shortcuts? Edit this file to match.", "#" * 79, ""]
    for sec, title in SECTIONS.items():
        out.append(f"── {title} " + "─" * (77 - len(title) - 4))
        for s, label, _, bind in KEYS:
            if s == sec:
                out.append(f"  {human(bind):<26}{label}")
        out.append("")
    out += ["── 9. MATE's own keys (unchanged) " + "─" * 44,
            "  alt + F1                  applications menu",
            "  alt + F2                  run dialog",
            "  ctrl + alt + l            lock screen",
            "  ctrl + alt + d            show desktop",
            "  ctrl + alt + arrows       switch workspace",
            "  ctrl + alt + Delete       log out / shut down",
            "  alt + Tab                 switch windows",
            "  alt + F4                  close window",
            "  alt + F10                 maximize window",
            "  Print / alt + Print       screenshot full / window",
            "  volume / mute / mic keys  MATE's media keys", ""]
    return "\n".join(out)


bindings = [k[3] for k in KEYS]
dups = {b for b in bindings if bindings.count(b) > 1}
if dups:
    sys.exit(f"duplicate bindings: {dups}")
with open("etc/dconf/db/local.d/50-kiro-mate-keybindings", "w", encoding="utf-8") as f:
    f.write(keyfile())
for path in ("usr/share/kiro-mate-keybindings/keybindings.txt", "etc/skel/.config/mate/keybindings.txt"):
    with open(path, "w", encoding="utf-8") as f:
        f.write(sheet())
# id, section header, sheet line, for kiro-new-keys.py (adds new keys to users whose list or sheet predates them)
with open("usr/share/kiro-mate-keybindings/keys.list", "w", encoding="utf-8") as f:
    f.writelines(f"kiro-{n:02d}\t── {s}.\t  {human(bind):<26}{label}\n"
                 for n, (s, label, _, bind) in enumerate(KEYS, 1))
print(len(KEYS), "keys")

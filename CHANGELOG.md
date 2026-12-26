# Changelog

All notable changes to **kiro-mate-keybindings** are documented here. Dates are `YYYY.MM.DD`, newest first.

## 2026.12.26

### Super + Ctrl + Shift + V: Virtual Machine Tweak Tool

- **What Changed:** Super + Ctrl + Shift + V opens the Virtual Machine Tweak Tool (Erik), next to G for the Gaming Tweak Tool, the same key on every Kiro
  desktop. With Virtual Machine Tweak Tool Premium installed it opens Premium.
- **Technical Details:** the key was free here. New users get it; existing users keep their own configuration.
- **Files Modified:** `50-kiro-mate-keybindings`, `keybindings.txt`, `generate-keys.py`, `keybindings.txt`, `keys.list`, `CHANGELOG.md`

## 2026.12.25

### What Changed
- **File manager, task manager and screenshot keys open MATE's own programs** (Caja, MATE System Monitor, MATE Screenshot). They called Thunar
  and two XFCE tools, which a system with only MATE does not have, so the keys did nothing there.

- **The file manager keys really open a window** (Super+Shift+Return, Super+Shift+F, Super+F8, Super+Shift+keypad Enter). In 26.12-09 they started Caja
  without a folder, which shows nothing, because Caja already runs to draw the desktop.
- **Super+X and Ctrl+Alt+K open MATE's own logout window when ArchLinux Logout is not installed.** They showed an error window.

### Technical Details
- `caja ~` through `sh -c`; the logout keys look for `archlinux-logout` first. Tested in a VM by real key presses, counting the windows that open.
- `generate-keys.py`: `thunar` → `caja`, `xfce4-taskmanager` → `mate-system-monitor`, `xfce4-screenshooter` → `mate-screenshot -i`; outputs
  regenerated. Ctrl+Shift+Print keeps gnome-screenshot, which every Kiro ISO has.
- 26.12-09 was only checked for running programs, not for a window: that is how the file manager keys slipped through.

### Files Modified
- `generate-keys.py`, `CHANGELOG.md`, `etc/dconf/db/local.d/50-kiro-mate-keybindings`, `etc/skel/.config/mate/keybindings.txt`,
  `usr/share/kiro-mate-keybindings/keybindings.txt`, `usr/share/kiro-mate-keybindings/keys.list`

## 2026.12.21

### What Changed
- **New keys now show in the keybindings overview (Super+Ctrl+S) for existing users.** It reads the user's
  `~/.config/mate/keybindings.txt`, copied
  from skel when the user was made. A login script now adds keys that are new since the last login to that sheet.

### Technical Details
- `kiro-new-keys.py`, started by `/etc/xdg/autostart/kiro-mate-new-keys.desktop`: the same code as in
  kiro-cinnamon-keybindings, with this package's paths at the top.
  MATE lists every key folder itself, so no list to fix: the script only adds missing sheet lines (first run: all
  of them; later runs: keys new since the last login). Each line goes at the end of its own section.
- `generate-keys.py` also writes `usr/share/kiro-mate-keybindings/keys.list` (id, section header, sheet line).
- Tested on riker with a copy of the script: an old sheet (before Super+Ctrl+Shift+G) and a sheet without
  every line outside section 1 both came out equal to the shipped sheet.

### Files Modified
- `generate-keys.py`, `README.md`, `CLAUDE.md`, `CHANGELOG.md`
- New: `usr/share/kiro-mate-keybindings/kiro-new-keys.py`, `usr/share/kiro-mate-keybindings/keys.list`,
  `etc/xdg/autostart/kiro-mate-new-keys.desktop`

## 2026.12.20

### What Changed
- **Super+Ctrl+Shift+G opens Gaming Tweak Tool**, the same key as on every other Kiro desktop (new last entry in generate-keys.py, outputs regenerated).

### Technical Details
- One new last entry in `generate-keys.py`; generated key files and keybindings.txt regenerated.

### Files Modified
- `generate-keys.py` and its generated outputs

## 2026.12.09

### What Changed
- **alt + f / alt + t: favourite / trash wallpaper**, as on ohmychadwm (Erik). Before, alt + f and alt + t were
  left unbound for app File/Tools menus. That was Claude's own call, never Erik's, and ohmychadwm and XFCE bind both.
- **The rest of ohmychadwm's keys where the desktop leaves them free** (Erik): super + KP_Enter terminal, super +
  shift + KP_Enter file manager, F12 terminal, ctrl + alt + q / w / comma (second keys for Alacritty Tweak Tool,
  Fastfetch Tweak Tool, Mintstick), ctrl + alt + k logout menu, super + ctrl + Print flameshot, alt + Left / Right
  previous / next wallpaper, alt + Up / Down pause / resume Variety, super + ctrl + space Variety selector, super +
  shift + Escape xkill, ctrl + Print xfce4-screenshooter, ctrl + shift + Print gnome-screenshot, super + v
  pavucontrol. MATE uses none of them.
  Not taken over: the pywal (alt + shift) keys and kiro-powermenu (Erik). Checked against the desktop's own schemas
  (Arch package defaults).

### Technical Details
- Two rows added to `generate-keys.py` after alt + n / alt + p; dconf file and both keybindings.txt regenerated.

### Files Modified
- generate-keys.py, etc/dconf/db/local.d/50-kiro-mate-keybindings, both keybindings.txt copies

## 2026.12.06

### What Changed
- **alt + n / alt + p: next / previous wallpaper**, as on ohmychadwm, next to super + alt + n/p (Erik). alt + f and
  alt + t stay free: they open the File and Tools menus in apps.
- **ctrl + alt + t opens alacritty** (MATE has no terminal key).
- **super + q and super + shift + q close the window** (as on the Kiro tiling window managers); alt + F4 stays.
- Initial package: the Kiro keys for MATE. 44 custom shortcuts from the ohmychadwm master set where MATE leaves the
  key free: terminal, file manager, browsers, editors, tweak tools, pavucontrol, wallpaper keys, lock, logout menu,
  key sheet. MATE's own keys stay; ctrl + alt + d (OBS elsewhere) and ctrl + alt + l (logout settings elsewhere)
  are MATE's show desktop and lock here.
- AZERTY fix: `kiro-mate-keys-regrab` (autostart, MATE only) re-applies the keyboard layout and makes MATE grab its
  custom shortcuts again once per login.

### Technical Details
- marco takes a single close key, so super + q / super + shift + q are custom shortcuts that send alt + F4 to the
  active window: `sh -c "sleep 0.3; xdotool key --clearmodifiers alt+F4"`. Without the pause MATE's own grab of
  super + q was still active and marco never saw the alt + F4 (tested). New dependency: xdotool.
- Custom shortcuts live on relocatable paths under `/org/mate/desktop/keybindings/` (`name`, `action`, `binding`),
  which mate-settings-daemon lists itself, so system dconf defaults in `/etc/dconf/db/local.d/` are enough; a user's
  own change wins. Super is written `<Mod4>`, as MATE does.
- At login X's core key map is QWERTY (keycode 24 = q) while `_XKB_RULES_NAMES` says be; it switches only at the
  first key press on the real keyboard. mate-settings-daemon grabs the shortcuts before that and never again, so
  a, q, z, w, m shortcuts failed on AZERTY. The helper waits for mate-settings-daemon, runs `setxkbmap` (re-applies
  the current rules to the core map) and writes each binding back (write + reset when it is still the default).
  Timed re-grabs without `setxkbmap` were not reliable: they only held after a key press had switched the map.
- Checked on a Belgian-layout test machine: two fresh logins, super + ctrl + a, super + Return and super + shift + f
  work at +40 s and +90 s; nothing stored in the user's dconf.

### Files Modified
- `etc/dconf/db/local.d/50-kiro-mate-keybindings`, `etc/skel/.config/mate/keybindings.txt`,
  `usr/share/kiro-mate-keybindings/keybindings.txt`, `usr/bin/kiro-mate-keys-regrab`,
  `etc/xdg/autostart/kiro-mate-keys-regrab.desktop`, `generate-keys.py`, README.md, CLAUDE.md, scaffold

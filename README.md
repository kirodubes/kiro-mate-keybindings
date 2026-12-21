# kiro-mate-keybindings

The Kiro keyboard shortcuts for the **MATE** desktop: the same keys the Kiro tiling window managers use (ohmychadwm
is the master), added where MATE leaves them free.

## What it ships

| Path | What |
|---|---|
| `/etc/dconf/db/local.d/50-kiro-mate-keybindings` | 47 MATE custom shortcuts as system defaults (incl. super + q / super + shift + q to close a window) |
| `/usr/bin/kiro-mate-keys-regrab` + `/etc/xdg/autostart/kiro-mate-keys-regrab.desktop` | makes the keys work on AZERTY keyboards (see below) |
| `/etc/skel/.config/mate/keybindings.txt` | the key sheet for new users |
| `/usr/share/kiro-mate-keybindings/keybindings.txt` | the same sheet, for users who already exist |
| `/etc/xdg/autostart/kiro-mate-new-keys.desktop` + `/usr/share/kiro-mate-keybindings/kiro-new-keys.py` | at login, adds keys that are new in an update to a user's key sheet |

Highlights: `super + Return` / `ctrl + alt + t` terminal (alacritty), `super + q` close window, `super + shift + f` file manager, `ctrl + alt + v/f/b/c/o` browsers,
`ctrl + alt + e` ArchLinux Tweak Tool, `alt + n` / `super + alt + n` next wallpaper, `super + ctrl + l` lock, `super + x` logout
menu, `super + ctrl + s` / `super + k` the key sheet. The full list is in
[keybindings.txt](usr/share/kiro-mate-keybindings/keybindings.txt).

## How it works

MATE reads custom shortcuts from `/org/mate/desktop/keybindings/` (Control Center > Keyboard Shortcuts).
This package sets them as **system dconf defaults**, so new and existing users get the keys at their next login, and
a shortcut a user changes or removes in Keyboard Shortcuts wins. MATE's own keys (ctrl + alt + l lock,
ctrl + alt + d desktop, alt + F1/F2, Print, the media keys, ...) are untouched.

**AZERTY keyboards:** at login X still uses the QWERTY key map while its layout says Belgian/French, and MATE grabs
the shortcuts then. Letters that sit elsewhere on AZERTY (a, q, z, w, m) would do nothing. The small autostart
helper re-applies the layout and lets MATE grab the shortcuts again, once per login. It stores nothing in your
settings and fixes your own MATE shortcuts on those letters too.

The key sheet in `~/.config/mate/keybindings.txt` is copied from skel when the user is made, so keys added in
a later update would be missing from it (and from the Super + Ctrl + S overview). A small script that runs at
login adds the lines of new keys to it.

## Install

```bash
sudo pacman -S kiro-mate-keybindings
```

ArchLinux Tweak Tool installs it with the MATE desktop.

## Changing the keys

Edit the list in `generate-keys.py` and run `python3 generate-keys.py` from the repo root: it writes `keys.list` (for
the login script), the dconf file
and both `keybindings.txt` copies, and stops on a duplicate key.

<!-- KIRO-FUNDING-FOOTER:START — managed by Kiro-HQ/cascade-readme-footer.sh -->
## Help fund Kiro

Everything I build here stays free and open — always. If Kiro or any of these
tools have ever saved you time or taught you something, a small monthly
contribution helps keep the work going. Donations target break-even, nothing
more — the core always stays free for everyone.

- GitHub Sponsors: https://github.com/sponsors/erikdubois
- Patreon: https://www.patreon.com/c/kiroproject
- YouTube memberships: https://www.youtube.com/@ErikDubois/join
- Ko-fi: https://ko-fi.com/erikdubois
- PayPal: https://www.paypal.me/erikdubois
<!-- KIRO-FUNDING-FOOTER:END -->

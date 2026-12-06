# Changelog

All notable changes to **kiro-mate-keybindings** are documented here. Dates are `YYYY.MM.DD`, newest first.

## 2026.12.06

### What Changed
- Initial package: the Kiro keys for MATE. 44 custom shortcuts from the ohmychadwm master set where MATE leaves the
  key free: terminal, file manager, browsers, editors, tweak tools, pavucontrol, wallpaper keys, lock, logout menu,
  key sheet. MATE's own keys stay; ctrl + alt + d (OBS elsewhere) and ctrl + alt + l (logout settings elsewhere)
  are MATE's show desktop and lock here.
- AZERTY fix: `kiro-mate-keys-regrab` (autostart, MATE only) re-applies the keyboard layout and makes MATE grab its
  custom shortcuts again once per login.

### Technical Details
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

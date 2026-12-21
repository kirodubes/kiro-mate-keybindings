# CLAUDE.md — kiro-mate-keybindings

The Kiro keys for MATE (X11, marco). User-facing description: [README.md](./README.md). Sibling of
`kiro-budgie-keybindings` and `kiro-plasma-keybindings`; Cinnamon and GNOME follow (Kiro-HQ MASTER_TODO).

## How it works
- MATE custom shortcuts: one dconf folder per key under `/org/mate/desktop/keybindings/` (`name`, `action`,
  `binding`, schema `org.mate.control-center.keybinding`); mate-settings-daemon lists the folders itself.
- Shipped as system dconf defaults: `/etc/dconf/db/local.d/50-kiro-mate-keybindings` (Kiro's dconf profile has
  `system-db:local`; pacman's dconf-update.hook compiles).

- **New keys after an update** (`kiro-new-keys.py`, autostart, every login; the same code in the Cinnamon, Budgie,
  GNOME and MATE packages, only the constants at the top differ): puts missing lines into `~/.config/mate/keybindings.txt` (the overview app reads that copy first).
  State in `~/.local/state/kiro-mate-keybindings/seen`. Its data, `keys.list`, comes from `generate-keys.py`.

## Do not change
- **`kiro-mate-keys-regrab` is needed on AZERTY.** X's core key map is QWERTY at login until the first key press;
  mate-settings-daemon grabs then and never again. The helper runs `setxkbmap` (no arguments) first, then rewrites the
  bindings. A re-grab without `setxkbmap`, or on a timer, is not reliable (tested). It is `#!/bin/sh`, silent, exits
  0 (autostart helper, like kiro-xfce-resume-redraw; listed in Kiro-HQ TEMPLATE_EXCLUSIONS.md).
- **Edit `generate-keys.py`, never the generated files**; then `ruff check generate-keys.py`.
- Bindings use `<Mod4>` for Super (the generator converts). Only keys MATE leaves free: ctrl + alt + d and l are MATE's.
- Testing keys on a Belgian box: the test keyboard sends key positions; press the AZERTY position (`q` for a).

## Build
Recipe `~/KIRO-PKG-BUILD-APPS/kiro-mate-keybindings`, flow `flow-kiro-mate-keybindings`, nemesis_repo. Erik runs it.

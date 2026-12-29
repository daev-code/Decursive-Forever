# Decursive on Octo build 70334

This candidate derives from John Wellesz’s official Decursive 2.9.0-RC5 Forever release, commit `5cc96ff4ef238ed2e2317e0dede3453b393caa42`. The client interface is 16001. The original options, translations, secure micro-unit frames, spell configuration, bindings and art are included. Source and bundled libraries retain their upstream notices. [Upstream release](https://github.com/2072/Decursive/releases/tag/2.9.0-RC5)

Octo changes dated 2026-12-01 cover player and pet spellbook bank selection, learned ranks, spell links, the Classic dispel rules used on Turtle, a server-backed seed catalogue for aura sounds, and the settings window’s Escape handling. Error messages stay with the native handler. A separately installed BugGrabber can still provide events. The packaged shared library leaves the client chat functions in place during upgrades.

The seed list contains 150 curses and one poison selected from the upstream alert catalogue. Each matches a hostile or explicitly negative aura effect and its dispel type in the project's Turtle spell data. Decursive still learns public debuffs through its regular scan and supports the player’s own alert selections. The client handles restricted aura sounds.

Offline tests covered learned rank and pet switching, alert registration and removal, restricted-state deferral, and Escape for multiple settings windows. Testing in the client remains open for first load, a secure click on a cursed or poisoned party member, and retesting with other addons enabled.

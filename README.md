# Desk Companion

A Spotify desk companion: a Pimoroni Tufty 2350 shows what's playing on Spotify
and controls it, through a small server running on a Windows PC.

```
Tufty 2350  --Wi-Fi/HTTP-->  PC server (Python)  --HTTPS-->  Spotify Web API
```

## Layout

- `tufty/apps/desk_companion/` – the badge app (MicroPython, Badgeware).
  Copy this folder to `/apps` on the TUFTY drive (double-tap RESET).
- `server/` – the PC server (coming in milestone 3).

## Buttons

| Button | Action |
| --- | --- |
| A | Previous track |
| B (tap) | Play / pause |
| B (hold ~1 s) | Like / save |
| C | Next track |
| UP / DOWN | Volume +/- 5% (repeats while held) |

## Milestones

1. Tufty hello world and button tester
2. Tufty Wi-Fi
3. PC logs in to Spotify
4. PC HTTP API
5. Tufty shows now playing
6. Buttons send commands
7. Album art
8. Polish and idle screen
9. Windows autostart

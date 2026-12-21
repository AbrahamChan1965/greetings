# SOS2 — Christmas card soundtrack length (for Codex)

Repo: AbrahamChan1965/greetings
Live: https://greetings.wordnspirit.com/christmas/
File: christmas/index.html + christmas/silent-night.mp3

## Abe's requirement
- Reference feeling/length: https://www.youtube.com/watch?v=iXa1yXr6iak
  "Silent Night (with Lyrics) | Peaceful Worship Song", duration 238s (3:58), measured.
- Card music must last the whole letter reading: at least 3:30, target 238s like reference.
- Quiet background level (about half of original Suno volume), fade out gently at end, no abrupt stop, no obvious loop seam.
- Autoplay on opening card (tap 中文/English), pause when video link clicked. CSP fix from PR #1 must stay.
- Preserve approved ZH/EN content, layout, joint signature, video link.

## Problem reported by Abe
Music stops mid-letter on his devices. Muse extended file to 238s
(9x28s crossfaded, volume 0.5, fade out last 12s) and deployed,
but Abe still reports sound ending halfway. Please diagnose why
(playback code, preload, file size 3.8MB, browser limits) and fix properly.
Verify duration actually served and played; report commit SHA.

## Update 2026-12-21 14:47 ET
Abe reports music stops at ~30s despite served file being 238s.
Muse suspected browser cache of old 28s file under same URL and
renamed soundtrack to christmas/silent-night-238.mp3 (deployed
9a5299a1), but Abe asks Codex to fix properly. Please verify on
real devices that playback continues past 30s to full 238s,
half volume, fade-out ending, and fix whatever stops it.

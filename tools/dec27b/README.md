# Dec 27 2026 (evening): second copy of progress in all 6 My Games games
Misty's fairy game progress was wiped twice on her iPad (offline, Home Screen My Games). Cause not proven; no wipe found in the game code.
keep.js (added by add_keep.py at the end of each game) keeps a merged copy in IndexedDB "my-games-keep", restores missing marks at start, asks for navigator.storage.persist().
Limit: if iPadOS clears the whole site, or the Home Screen icon is deleted, both copies go. Only Save progress files or cross-device sync cover that (Firebase sync still waiting on her Project ID).
Half-done places kept per game raised from 40 to 80. Drawings unchanged. sw.js cache my-games-72. A NEW game must get keep.js too (add it to G and run add_keep.py).
Test: python3 tools/dec27b/test_keep.py. Next free k/seed numbers: see dec27/README.md.

# The Patient Journey · Site edition

[Download the complete site edition](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/willow-site-edition/dist/downloads/Patient_Journey_Site_Edition.h5p)

This branch reproduces the revision 59 web player using an original H5P content type, H5P.WillowJourney 1.0. The package includes the library, editable scene fields, all 34 clips, posters and reduced-motion narration. Playback is local to Moodle. The original [Branching Scenario package](https://github.com/nadirshahferoze7/H5PAwards/tree/version-5) remains separate.

## Moodle HVP pilot

1. Use a test course. An administrator with permission to install custom H5P libraries should review the JavaScript and install the full package in Interactive Content (mod_hvp). A host limited to approved Hub libraries may reject it.
2. Create a separate activity. Use the scene groups to edit headings, dialogue, decisions and destinations, quiz answers, data rows, recap and media. Update both the narrated video and the audio fallback when changing spoken text. Keep scene numbering intact. Fixed templates, field labels and positioning live in the player source. The stock branching graph editor is available in the original edition.
3. Compare at equal viewport sizes. The host can constrain the available width or show its own frame. Test fullscreen, phone layout and keyboard controls. If the browser blocks initial playback, use Play narration.
4. Test a mid-speech transition, both fictional forms, wrong and correct quiz answers, all act restarts and the final recap. Normal playback uses the video's soundtrack. Reduced motion uses only the separate audio. Replay returns to a paused briefing.
5. Check the gradebook and completion settings. Reaching the recap emits one completed xAPI result worth one point. The knowledge check allows retries. Save a copy after editing and re-open it to verify the changes. Moodle import, editor round trip and LMS tracking require testing on the destination server.

## Build and checks

Run `python3 site-edition/build.py` at the repository root to rebuild from dist/index.html, dist/act.js and their assets. The output is dist/downloads/Patient_Journey_Site_Edition.h5p. The builder uses only the standard library. It regenerates the package from source and overwrites that output file.

For the browser comparison use a clean checkout with Python, Playwright, Google Chrome at /usr/bin/google-chrome, curl, unzip and sha256sum. Run `bash site-edition/test/run.sh`. This fetches pinned H5P core scripts for testing, checks their digests, unpacks the activity and serves it on localhost. The test compares the live website source and H5P runtime at 1440 × 810 and 390 × 670. It checks text, selected element positions, playback, navigation, quiz feedback, replay and completion. It also compares every decision destination recursively. These checks do not simulate Moodle permissions or its editor.

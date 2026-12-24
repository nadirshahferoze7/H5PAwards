[Patient_Journey_Moodle.h5p](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_Moodle.h5p) is the tested 7.26 MB copy for sites with the standard Course Presentation 1.25 libraries installed. Open a new Interactive Content activity and upload it. Wait for the title and slides before saving.\n\nOn a clean Moodle 4.5 test course, the corrected Willow_HVP.h5p passed validation and installed 63 standard libraries. The Hub showed success before the slides were visible. A fresh activity using Patient_Journey_Moodle.h5p then opened all 34 slides in the editor. Save and display loaded the HVP activity.\n\nThe files below are historical. The original Patient_Journey_HVP.h5p omitted Interactive Video 1.27 required by its editor.\n\n# The Patient Journey · Native Moodle HVP edition

[Content-only H5P](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_HVP_Content_Only.h5p) · [Full H5P with standard libraries](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_HVP.h5p)

Use the content-only file in a new Moodle Interactive Content (mod_hvp) activity if the standard content types are installed. It contains lesson data and media only. The full file adds the standard H5P libraries from the original Version 5 archive. A host can restrict library installation. Neither file requires H5P.WillowJourney, a theme override or a remote website.

## Compact import copy

Patient_Journey_Moodle.h5p is a 7.26 MB content-only package for the older Course Presentation 1.25 library set. Both reduced-size versions preserve the same 34 video streams, buttons and slides. They use 420 px posters and 48 kbps mono narration. Run `python3 native/compact.py` at the repository root with FFmpeg installed and then `python3 native/hub.py` for the Hub variant. The live Hub can change. For exact reproduction keep the checked-in export.

## What learners see

The 34 slides use Course Presentation in Active Surface mode. The written choices are on the slide. Select a mint button to continue, or use the secondary Restart Act control where shown. The video contains the voice. Press play on each slide to start it. The final recap stays onscreen until the learner selects Replay the journey.

## Editing in HVP

- Use Course Presentation 1.25, Video 1.6, Advanced Text 1.1, Exportable Text Area 1.3 and Multiple Choice 1.16 with their normal dependencies. Make a copy of the activity before editing.
- Slide numbers are one-based. Add one to a [storyboard](../STORYBOARD.md) scene number. Act starts are slides 1, 8, 15 and 25. The recap is slide 34.
- Each button uses a native Go to slide area over an editable text label and a background shape. Edit the link target and title in Go to slide and the wording in Text. If repositioning a button, align both elements and adjust the background artwork.
- Replace both a video's MP4 and poster in the editor. Keep autoplay and looping off. Each MP4 carries its own voice, so adding Audio would duplicate it.
- Use fictional entries on slides 2 and 5. The two fields are optional. On slide 6, Check gives feedback and the separate Continue control moves on. Native slide links cannot require form completion or a correct answer. Returning to a slide can preserve answers or the video position.
- This presentation uses a fixed aspect ratio. On small screens use landscape or fullscreen. The host can show its own fullscreen control. The native course player controls progress and attempts. Replay navigates to slide 1 within the activity.

## Test and rebuild

Upload to a practice course first. Play a clip and advance while it is speaking. Check the two fields, quiz retry, each decision, restart controls, final recap and replay. Re-open the saved activity and check Moodle completion tracking. H5P core testing does not validate a specific Moodle installation or gradebook.

From the repository root, run `python3 native/build.py` with Python 3.9 or newer. It reads the Version 5 JSON and approved website assets. The older full Version 5 package supplies the stock libraries. Rebuilding overwrites generated packages. Keep any Moodle edits in a separate export.

The browser test runs with `bash native/run.sh` in a clean Linux checkout with Google Chrome, Python Playwright, curl and sha256sum. It fetches pinned H5P core scripts for the test host and checks their hashes. No network calls are needed by the packaged lesson outside the H5P host.

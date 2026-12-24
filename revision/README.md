# The Patient Journey for Moodle Interactive Content

[Patient_Journey_Aligned.h5p](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/hvp-layout/dist/downloads/Patient_Journey_Aligned.h5p)

## Using this edition

1. Add a fresh Interactive Content (mod_hvp) activity in a test course. Choose Upload, select the file and click Use. Wait until the editor displays the title and slides. Save and display.
2. Test on the activity page. H5P suppresses automatic playback in the authoring tool. If the browser blocks sound on entry, use the player controls to start the first clip.
3. Select the labelled actions to advance. The optional fields on slides 2 and 5 are for fictional details. On slide 6 use Check for feedback, then Continue after checking. Each clip plays once. The recap stays visible until the learner chooses Replay.

This content-only file uses Course Presentation 1.25 in Active Surface mode and standard H5P components. It assumes the site's HVP installation has the required libraries. It ships no custom library, CSS or scripts. The native player and browser determine playback permission and the appearance of media controls, quiz feedback and input fields. The presentation is fixed at 16:9. Use fullscreen on small displays.

## Editing and recovery

Edit text, video, quiz and Go to slide targets in HVP. The underlying button shapes, column colours and table fills are part of each slide background. Move the label, target area and matching background together. Slide numbers in the editor start at 1. The source scene numbers start at 0. Act starts are slides 1, 8, 15 and 25. The recap is slide 34. A slide link does not enforce a quiz score or a completed form.

Each MP4 contains its own narration and has a 520 ms lead-in before the action and voice. Leave autoplay on and looping off. Do not add a separate audio track. Native navigation can retain answers and playback positions on return.

The ready-to-upload file above needs no build step. To reproduce the package after a full checkout with the media available, use Python 3 and FFmpeg with ffprobe from the repository root.

```sh
python3 revision/prepare.py
python3 revision/build.py
python3 revision/verify.py
```

The build reads the Version 5 storyboard in dist/act.js, the native scene templates in v5/native, the MP4s in dist and the compact poster images in dist/downloads/Patient_Journey_Moodle.h5p. Different FFmpeg versions may produce different bytes. The verification script checks the embedded media, lead-in, 34 scenes, 576 paths and explicit replay. Pass a saved H5P content JSON path as the first argument to check its navigation and video settings separately.

## Moodle test

In a disposable Moodle 4.5 course with mod_hvp and Chrome, the editor opened all 34 slides. After Save and display, the test navigated the slides in order using the on-slide links while narration was still playing. All 34 clips started unmuted and no two playing videos were observed past their silent lead-ins at the same time. The quiz scored 2/2. A separate check of the saved content JSON counted 576 paths. This does not cover every browser, autoplay policy or Moodle theme.

At 1139 px presentation width, the test detected no vertical overflow on first visits. At 716 px the native quiz reported overflow after answering and revisiting. Use fullscreen if feedback extends beyond the visible area. The Moodle course drawer covered part of the narrow screenshots, so the visual check at that width was partial.

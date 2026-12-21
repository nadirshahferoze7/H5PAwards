# Moodle HVP guide · Version 4

## Import

1. Use a practice course and add an **Interactive Content (HVP)** activity.
2. Choose **Upload** and select the [full package](dist/downloads/Patient_Journey_4_Acts_v4.h5p) or the [content-only package](dist/downloads/Patient_Journey_4_Acts_v4_Content_Only.h5p). Keep the .h5p extension. The source ZIP is for archiving.
3. If the host needs library updates, ask its administrator to install or approve compatible versions. The main activity uses Branching Scenario 1.8 with Course Presentation 1.25.
4. Save the activity, open it as a learner and choose **Start with narration**. If playback is blocked, use the first slide’s audio controls.

## Edit the activity

Open the activity settings and select an item in the Branching Scenario editor. Use Course Presentation to change slide text, artwork, embedded audio, text areas or the multiple-choice question. Use a branching question to change alternatives and their destinations. The [storyboard](STORYBOARD.md) lists the intended paths. Web scene numbers differ from H5P node numbers because H5P adds decision dialogs.

The closing slide is the final Course Presentation. It holds the six learning points, team artwork and audio. **Finish** opens the built-in completion message with a separate image and optional replay. Keep both pictures in sync if changing the ending. Export a copy after editing and test the export in another practice activity.

## Acceptance checks

- Try fictional entries that differ from the examples. H5P text areas and the Lean quiz allow Continue. The web version requires both fields and the correct pair of answers. Moodle may retain the entered data.
- Choose the identity check in the quiz and confirm the hint identifies the two avoidable steps. Retry using duplicate typing and waiting.
- Test both a direct route and a route with corrective feedback. The Gemba walk is guided. The story should move forward even after a poor decision.
- Review the pilot figures and the final comparison. Open **See your project recap**, check the audio and artwork, and choose **Finish**. Only an explicit replay should restart the journey.
- Check the Moodle completion report and gradebook against the course settings. The branching choices are formative. Reaching the end of the story alone does not verify the Moodle configuration.

These are deployment checks. This release has been tested in a standalone player. Its Moodle import, editing and reporting still need validation on the target host.

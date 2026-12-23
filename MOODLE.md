# Moodle HVP guide · Version 5

[Play Version 5](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?v=5) · [Full H5P](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/downloads/Patient_Journey_4_Acts_v5.h5p) · [Content-only H5P](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p)

Choose Interactive Content (HVP), upload one .h5p and save a test activity. The full file includes the H5P libraries. The smaller file uses libraries already installed on the server. Check Branching Scenario 1.8, Course Presentation 1.25 and Video 1.6 as well as the activity’s question types.

In the editor, open the relevant Course Presentation. Dialogue, forms, tables and questions are native elements. The MP4 combines animation and voice. Replace the Video and its poster together and keep the controls visible and looping off. Adding a second narration track would play the voice twice. The native cover opens scene 00 with **Start with narration**. Edit the briefing on that first Course Presentation slide. Its video includes the welcome and project goal.

Test the introduction, both fictional forms, quiz and a decision with feedback. Move forward during playback and check that the previous clip stops. Confirm the recap plays and Finish leaves the completion message on screen. Check completion reporting in your course. If autoplay is restricted, use the video’s play button.

## Previous release · Version 4.1

## Import

1. Use a practice course and add an **Interactive Content (HVP)** activity.
2. Choose **Upload** and select the [full package](dist/downloads/Patient_Journey_4_Acts_v4.1.h5p) or the [content-only package](dist/downloads/Patient_Journey_4_Acts_v4.1_Content_Only.h5p). Keep the .h5p extension. The source ZIP is for archiving.
3. If the host needs library updates, ask its administrator to install or approve compatible versions. The main activity uses Branching Scenario 1.8 with Course Presentation 1.25.
4. Save the activity, open it as a learner and choose **Start with narration**. If playback is blocked, use the first slide’s audio controls.

## Edit the activity

In the Branching Scenario editor, open the start screen and edit **Course Details** to change the challenge, learner roles or fictional-data reminder. Keep the opening separate from scene 00, the first narrated slide.

Select a scene in the editor. Use Course Presentation to change slide text, artwork, embedded audio, text areas or the multiple-choice question. Use a branching question to change alternatives and their destinations. The [storyboard](STORYBOARD.md) lists the intended paths. Web scene numbers differ from H5P node numbers because H5P adds decision dialogs.

The closing slide is the final Course Presentation. It holds the six learning points, team artwork and audio. **Finish** opens the built-in completion message with a separate image and optional replay. Keep both pictures in sync if changing the ending. Export a copy after editing and test the export in another practice activity.

## Acceptance checks

- Start a fresh attempt. Check for “Can you make check-in faster without increasing errors?” and the patient, administrator and return visit instructions. Select **Start with narration** and confirm that the introduction plays once.
- Try fictional entries that differ from the examples. H5P text areas and the Lean quiz allow Continue. The web version requires both fields and the correct pair of answers. Moodle may retain the entered data.
- Choose the identity check in the quiz and confirm the hint identifies the two avoidable steps. Retry using duplicate typing and waiting.
- Test both a direct route and a route with corrective feedback. The Gemba walk is guided. The story should move forward even after a poor decision.
- Review the pilot figures and the final comparison. Open **See your project recap**, check the audio and artwork, and choose **Finish**. Only an explicit replay should restart the journey.
- Check the Moodle completion report and gradebook against the course settings. The branching choices are formative. Reaching the end of the story alone does not verify the Moodle configuration.

The 4.1 packages passed structural checks. Test import, editing, audio, completion and reporting in your target Moodle environment.

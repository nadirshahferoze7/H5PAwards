# Current Moodle HVP download

[Patient_Journey_Audio.h5p](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/hvp-layout/dist/downloads/Patient_Journey_Audio.h5p) · [Setup, editing and verification](revision/README.md)

Use this standard Course Presentation with autoplay. It has 34 learner screens and 35 editor slots. Slot 2 is silent and bypassed to keep reception audio out of the opening screen. Keep it in place. Test in Save and display. On browsers that require interaction, start the first video manually. This branch preserves the earlier downloads for recovery. The older manual-play instructions below apply only to those editions.

## Earlier builds

[Patient_Journey_Moodle.h5p](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_Moodle.h5p) is the tested 7.26 MB copy for sites with the standard Course Presentation 1.25 libraries installed. Open a new Interactive Content activity and upload it. Wait for the title and slides before saving.

On a clean Moodle 4.5 test course, the corrected Willow_HVP.h5p passed validation and installed 63 standard libraries. The Hub showed success before the slides were visible. A fresh activity using Patient_Journey_Moodle.h5p then opened all 34 slides in the editor. Save and display loaded the HVP activity.

The files below are historical. The original Patient_Journey_HVP.h5p omitted Interactive Video 1.27 required by its editor.

# The Patient Journey · Standard HVP edition

[Download the native content-only H5P](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_HVP_Content_Only.h5p) · [Full H5P with standard libraries](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/native-hvp/dist/downloads/Patient_Journey_HVP.h5p) · [Editing guide](native/README.md)

For Moodle sites that allow only installed HVP components, use the content-only file above. It uses Course Presentation with Active Surface and standard media and question elements. No custom library is required. Narration starts on demand. The mint controls sit directly on each slide.

The rest of this document covers the archived Version 5 Branching Scenario, which is the build input. Its download links refer to that earlier edition.

---

# The Patient Journey · Final Version 5

**Can you make check-in faster without increasing errors?** Start as Alex at Willow Hospital, lead a pilot as the administrator, then return as Alex to experience the result. All records and results are fictional. Use invented contact details only. Illustrations and voices are AI-generated.

[Play revision 59](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?rev=59) · [Download everything from GitHub](https://github.com/nadirshahferoze7/H5PAwards/archive/refs/heads/version-5.zip) · [Recovery guide](RECOVERY.md)

## [Download the full Version 5 H5P](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/version-5/dist/downloads/Patient_Journey_4_Acts_v5.h5p)

Upload this single file directly in [Moodle HVP](MOODLE.md). It includes the H5P libraries and all 34 narrated scenes. No extraction or restore script is required. If your site already has the libraries, you can also use the [content-only H5P](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p).

For the complete source, download the branch ZIP above. Both ready-to-use files are in **dist/downloads**. The two recovery parts are an optional backup. Keep the 4.1 H5P as the build input. Earlier source ZIPs and the nursing demo are historical.

## Find the source

| Goal | Open |
| --- | --- |
| Read the script and trace choices | [Storyboard](STORYBOARD.md) |
| Find artwork, voices and clips by scene | [Media index](MEDIA.md) |
| Edit or republish the web player | [Website](dist) and [maintenance](MAINTENANCE.md) |
| Inspect the native H5P data | [Manifest](v5/native/h5p.json) and [scenario](v5/native/content/content.json) |
| Rebuild the animations or both packages | [Production guide](v5/README.md) |
| Check the release and test scope | [Project status](PROJECT_STATE.md) and [checksums](SHA256SUMS) |

## What learners do

| Act | Decisions and activities | Narrated screens available | Branching questions |
| --- | --- | ---: | ---: |
| 1 · The patient visit | Enter details twice, question the duplication and recognise Lean waste. | 7 | 1 |
| 2 · Plan the pilot | Read the baseline, choose a project charter and test a shared record. | 7 | 2 |
| 3 · Investigate the results | Review the pilot, take a guided Gemba walk and use the Five Whys. | 10 | 2 |
| 4 · Improve and return | Test a change using Kaizen and PDCA, return as Alex and hear the final recap. | 10 | 3 |
| **Total** | **26 to 34 narrated screens on a single route** | **34** | **8** |

The final recap shows the team celebrating, with [closing narration](dist/closing.mp3) and six lessons from the project. Replay is optional. The H5P confirmation screen after **Finish** is separate from the narrated slides.

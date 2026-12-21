# The Patient Journey

**Version 4 · Four acts · Willow Hospital**

Why does Alex have to fill in the same form twice? First you experience the delay as a patient. Then you lead a project to reduce it. The pilot cuts check-in time, but errors rise. Follow a record through the clinic, find the missing check and test a change before you return as Alex.

All patients, staff, records and results are fictional. Use invented contact details only. The illustrations and narration are AI-generated.

## Get Version 4

| File | Use it for |
| --- | --- |
| [Full H5P package](dist/downloads/Patient_Journey_4_Acts_v4.h5p) | Import the activity with its H5P libraries. Installing libraries can require admin access. |
| [Content-only H5P package](dist/downloads/Patient_Journey_4_Acts_v4_Content_Only.h5p) | Import the same activity where the compatible libraries are already installed. |
| [Source archive](Patient_Journey_4_Acts_v4_Source.zip) | Restore the approved web files, media, two packages, script and verification code together. |
| [Storyboard](STORYBOARD.md) · [Media index](MEDIA.md) | Review the dialogue, illustrated scenes, audio tracks, choices and destinations. |

On the GitHub file page choose **Download raw file**. For Moodle, upload just one H5P package. The [Moodle guide](MOODLE.md) explains how to edit and test it.

## What learners do

| Act | Decisions and activities | Narrated screens available | Branching questions |
| --- | --- | ---: | ---: |
| 1 · The patient visit | Enter details twice, question the duplication and recognise Lean waste. | 7 | 1 |
| 2 · Plan the pilot | Read the baseline, choose a project charter and test a shared record. | 7 | 2 |
| 3 · Investigate the results | Review the pilot, take a guided Gemba walk and use the Five Whys. | 10 | 2 |
| 4 · Improve and return | Test a change using Kaizen and PDCA, return as Alex and hear the final recap. | 10 | 3 |
| **Total** | **26 to 34 narrated screens on a single route** | **34** | **8** |

The final recap shows the team celebrating, with [closing narration](dist/closing.mp3) and six lessons from the project. Replay is optional. The H5P confirmation screen after **Finish** is separate from the narrated slides.

## Run the website

From the repository root, run the following command with Python 3.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

[Start the visit](http://127.0.0.1:8000/) or [review the ending](http://127.0.0.1:8000/#ending). The fragments `#act1` through `#act4` open each act. If automatic playback is blocked, use the narration button.

## Check and maintain the release

Run `python3 verify.py` to check the scenario and packages. Run `sha256sum -c SHA256SUMS` from the repository root to check the saved files. See [project status](PROJECT_STATE.md) for the test scope and [maintenance notes](MAINTENANCE.md) for the source layout.

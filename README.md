# The Patient Journey

## Version 5 · Four animated acts

[Play Version 5](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?v=5) · [Full H5P](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/downloads/Patient_Journey_4_Acts_v5.h5p) · [Content-only H5P](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p)

All 34 narrated scenes use a fixed background with facial expressions, hand gestures, moving diagrams or an award highlight. The opening now narrates the project goal. The eight decisions, two forms, Lean question and six-part recap are preserved. All 576 routes reach Finish.

The full export is on the private Version 5 site. To recreate it locally run `python3 v5/course.py`. See the [animation and export guide](v5/README.md), [storyboard](STORYBOARD.md), [Moodle instructions](MOODLE.md) and [verification record](PROJECT_STATE.md).

## Version 4.1 · Four acts · Willow Hospital

[Play The Patient Journey](https://patient-journey-act1-nf.workspace-290153.chatgpt.site/?v=4.1) · [Download the H5P packages](https://patient-journey-act1-nf.workspace-290153.chatgpt.site/downloads/?v=4.1)

**Can you make check-in faster without increasing errors?** Start as Alex and notice what slows you down at Willow Hospital. Then take charge as the hospital administrator. Use Lean project management to test a change, investigate the results and decide what to keep. Return as Alex to experience the next visit.

Version 4.1 opens with a short briefing that explains the challenge and the change of roles. Choose **Start with narration** to begin Act 1. The briefing uses the native H5P start screen and leaves all 34 narrated scenes unchanged.

All patients, staff, records and results are fictional. Use invented contact details only. The illustrations and narration are AI-generated.

## Get Version 4.1

| File | Use it for |
| --- | --- |
| [Full H5P package](dist/downloads/Patient_Journey_4_Acts_v4.1.h5p) | Import the activity with its H5P libraries. Installing libraries can require admin access. |
| [Content-only H5P package](dist/downloads/Patient_Journey_4_Acts_v4.1_Content_Only.h5p) | Import the same activity where the compatible libraries are already installed. |
| [Source archive](Patient_Journey_4_Acts_v4.1_Source.zip) | Restore the original 4.1 handoff with the web player, media, both H5P exports, storyboard and checks. |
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

[Open the briefing](http://127.0.0.1:8000/) or [review the ending](http://127.0.0.1:8000/#ending). The fragments `#act1` through `#act4` skip the briefing and open each act. If automatic playback is blocked, use the narration button.

## Check and maintain the release

Run `python3 verify.py` to check the scenario and packages. Run `sha256sum -c SHA256SUMS` from the repository root to check the saved files. See [project status](PROJECT_STATE.md) for the test scope and [maintenance notes](MAINTENANCE.md) for the source layout.

## Previous release

The [Version 4 snapshot](https://github.com/nadirshahferoze7/H5PAwards/tree/d0dce2100b236ed4abea4cc0d29c81f19fd26107) preserves the earlier introduction. Its [full package](dist/downloads/Patient_Journey_4_Acts_v4.h5p), [content-only package](dist/downloads/Patient_Journey_4_Acts_v4_Content_Only.h5p) and [source ZIP](Patient_Journey_4_Acts_v4_Source.zip) remain available.

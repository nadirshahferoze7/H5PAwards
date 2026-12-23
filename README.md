# The Patient Journey · Final Version 5

**Can you make check-in faster without increasing errors?** Start as Alex at Willow Hospital, lead a pilot as the administrator, then return as Alex to experience the result. All records and results are fictional. Use invented contact details only. Illustrations and voices are AI-generated.

[Play revision 59](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?rev=59) · [Download everything from GitHub](https://github.com/nadirshahferoze7/H5PAwards/archive/refs/heads/version-5.zip) · [Recovery guide](RECOVERY.md)

## Start here on a new computer

1. Download and extract the entire **version-5** branch ZIP.
2. On Windows double-click **RESTORE-V5.cmd**. On Mac or Linux run `sh restore-v5.sh`. This joins the two archived parts offline and verifies the full file.
3. Open **dist/downloads/Patient_Journey_4_Acts_v5.h5p** in [Moodle HVP](MOODLE.md). If all libraries are installed, the [content-only H5P](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p) is ready without assembly.

The [hosted full H5P](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/downloads/Patient_Journey_4_Acts_v5.h5p?rev=59) is a convenience copy. GitHub contains the complete backup. Keep the 4.1 H5P in place as the build input. Earlier source ZIPs and the nursing demo are historical.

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

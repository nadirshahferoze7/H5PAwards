# Project status · Version 5

[Optional offline recovery](RECOVERY.md)

[Play Version 5](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?rev=59) · [Download the full Version 5 H5P](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/version-5/dist/downloads/Patient_Journey_4_Acts_v5.h5p) · [Content-only H5P](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p)

## 23 December 2026

Revision 59 includes the final closed-mouth artwork in scenes 11 and 32. The repository includes the single full package, its two backup parts, a standalone content-only export and snapshots of both native JSON files. A clean extraction restored the full package and a separate Python rebuild reproduced both approved SHA-256 digests.

Scene 00 now narrates the project goal. The director, receptionist, IT colleague and patient use individual speech contours. The director’s hand gesture is restored. The two seated speakers move within fixed silhouettes. The meeting scene uses a separate mouth and jaw adjustment during the IT line. The nurse settles before the results and recap clips end. The revised opening was tested in a local H5P player.

All four acts are animated. The web player and H5P use identical MP4s. The previous 4.1 exports and the nurse excerpt remain available.

- A local H5P core player ran the full-length path, including the eight feedback choices. Arbitrary fictional fields, 2/2 quiz scoring, video changes, the recap, Finish and the stationary completion screen were checked. Two poster poses and a Kaizen prompt were refined before final export.
- Both final archives passed integrity checks, media checks, comparisons against the original dialogue, native content and all 576 forward paths. Each decoded narration matched its source. Motion and a stationary background region were checked on every clip.
- The Sites preview played the opening, accepted the reception form, advanced to the nurse and restarted Act 1 with the matching audio.
- Moodle HVP import, editing and completion reporting still need verification on the target installation.

## Version 4.1 · 22 December 2026

[Open the published simulation](https://patient-journey-act1-nf.workspace-290153.chatgpt.site/?v=4.1). A short opening now sets the goal, explains the two roles and previews the return visit. The H5P packages change only the course details on the built-in start screen. The web player adds a matching opening and returns there on voluntary replay. The act links still go directly to the selected act.

## Simulated project outcomes

| Measure | Baseline | Pilot | Final |
| --- | ---: | ---: | ---: |
| Average check-in | 12 min | 5 min | 6 min |
| Duplicate entry | 100% | 10% | 2% |
| Records with errors | 3% | 14% | 1% |
| Patient satisfaction | 65% | 88% | 95% |

The faster pilot missed the accuracy target. The team assigned confirmation to reception, updated only changed details and kept the identity check. The final process met both targets.

## Earlier verification record · 4.1

- Both H5P variants contain the same scenario content. The full package includes library files.
- The route checks cover all 576 combinations of the eight branching decisions. All reach the narrated recap and Finish. This count excludes voluntary replay, quiz retries and form values.
- The published 4.1 link displayed the new opening. In the desktop preview, **Start with narration** opened the first patient scene and the playback controls switched to Pause.
- Version 4 testing covered the web ending and a focused standalone preview of the H5P ending. The closing audio and slides are unchanged. The updated H5P opening still needs a visual check on the target host.
- Package integrity, source archive extraction, media matches and the web data were checked during backup. See [maintenance notes](MAINTENANCE.md) for repeatable checks.

Moodle HVP import, editing, grade reporting and completion settings remain unverified on the target server. The [Moodle checklist](MOODLE.md) covers those checks.

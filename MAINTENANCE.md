# Maintaining The Patient Journey · Version 5

The [Version 5 guide](v5/README.md) covers layer exports, individual renders, both package variants and automated checks. The story is inherited from the frozen 4.1 export. Rebuild with `python3 v5/course.py` before testing. The web player uses the numbered MP4s in dist/motion, except scene 02 which retains its approved filename. See [the media index](MEDIA.md).

## How the sources fit together

[Restore the approved files](RECOVERY.md) before editing. Keep a clean copy of the release for comparison.

- **Website** — The player reads [index.html](dist/index.html) and [act.js](dist/act.js). Keep the story embedded in the JavaScript aligned with [storyboard.json](storyboard.json). Check the briefing and recap separately. The [readable storyboard](STORYBOARD.md) includes both.
- **Native H5P** — [course.py](v5/course.py) reads the 4.1 full export, converts its slides and packages the final clips and posters. The [native JSON snapshot](v5/native) is an exact reference extracted from the approved export. Editing the snapshot alone has no effect on the builder. For manual edits use [HVP](MOODLE.md) and export a new copy.
- **Media** — The original recordings, approved renders and artwork are committed. New spoken lines require replacement audio. Use [meeting.h](v5/meeting.h) and [it-closed.png](v5/it-closed.png) for the team shots, [it.h](v5/it.h) for the desk and [accents.h](v5/accents.h) for gestures.
- **Tests** — Run `python3 verify.py` for the legacy baseline and shared story data. Run `python3 v5/check.py` for both restored Version 5 packages, all routes and decoded media. The second check requires NumPy and FFmpeg.

## Historical notes for the 4.1 build input

## Source map

| Location | Purpose |
| --- | --- |
| [storyboard.json](storyboard.json) and [STORYBOARD.md](STORYBOARD.md) | Structured scenario and readable script with branch destinations. |
| [lines.json](lines.json) | Speech text and synthetic voice for each utterance. |
| [dist/act.js](dist/act.js) and [dist/index.html](dist/index.html) | Web player, embedded story data, controls and layout. |
| [Media index](MEDIA.md) | Direct links to the 11 illustrations and 34 recordings. |
| [dist/downloads](dist/downloads) | Native H5P exports and the website download page. |
| [verify.py](verify.py) | Python 3 checks for the web data, packages, media references and forward routes. |
| [SHA256SUMS](SHA256SUMS) | File integrity manifest for the repository snapshot. |

## Edit the opening

Update the `opening` object in [storyboard.json](storyboard.json) and the embedded data in [dist/act.js](dist/act.js). Keep [STORYBOARD.md](STORYBOARD.md) and the native H5P **Course Details** field in sync. Re-export both packages if the wording changes. Open the web root without an act fragment to test the briefing. Select **Start with narration** to check scene 00. The opening has no separate audio track.

## Change a scene

1. Find the scene in the storyboard. Each row of `s` holds an image number, title, dialogue and choices. Each choice contains its label and destination. Scene numbers start at zero. The act starts are 0, 7, 14 and 24.
2. Edit the structured data, readable storyboard, utterance list and matching player data together. Match audio by complete filename. Scene 11 combines four speakers in one recording. The 33 existing clips retain their visit-v3 filenames in Version 4.1. The separate final recording is [closing.mp3](dist/closing.mp3).
3. The web destination -1 displays the narrated recap. H5P inserts a final presentation before its built-in completion screen. Edit H5P separately using the [Moodle guide](MOODLE.md). Changing JavaScript alone will not change the exported packages.
4. Check the visible wording, pronunciation, decisions and figures. Verify that rapid navigation stops the previous recording and that both correct and corrective paths reach the final results.
5. Export both H5P variants and run `python3 verify.py`. Review the checks when intentionally changing the scene count, media naming or branch structure. Test the website and H5P player before publishing.

## Preserve a release

The repository’s `dist/` matches the published 4.1 site. The [4.1 source ZIP](Patient_Journey_4_Acts_v4.1_Source.zip) preserves the earlier handoff byte for byte. Its start button includes a decorative arrow that was removed for publication. The website also retains the older H5P files for existing links. The repository verifier selects only the 4.1 exports. Both current packages are identical to their archived copies.

Keep the approved source ZIP intact. Its embedded README records the original handoff, while the repository documentation describes the Git backup. For a new release, assign new artifact names, update download links, build a fresh archive and regenerate the integrity manifest from the intended tracked files. Never include .git, credentials, test fixtures or personal details in a distribution.

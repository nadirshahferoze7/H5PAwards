# Maintaining The Patient Journey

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

## Change a scene

1. Find the scene in the storyboard. Each row of `s` holds an image number, title, dialogue and choices. Each choice contains its label and destination. Scene numbers start at zero. The act starts are 0, 7, 14 and 24.
2. Edit the structured data, readable storyboard, utterance list and matching player data together. Match audio by complete filename. Scene 11 combines four speakers in one recording. The 33 existing clips retain their visit-v3 filenames in Version 4. The separate final recording is [closing.mp3](dist/closing.mp3).
3. The web destination -1 displays the narrated recap. H5P inserts a final presentation before its built-in completion screen. Edit H5P separately using the [Moodle guide](MOODLE.md). Changing JavaScript alone will not change the exported packages.
4. Check the visible wording, pronunciation, decisions and figures. Verify that rapid navigation stops the previous recording and that both correct and corrective paths reach the final results.
5. Export both H5P variants and run `python3 verify.py`. Review the checks when intentionally changing the scene count, media naming or branch structure. Test the website and H5P player before publishing.

## Preserve a release

Keep the approved source ZIP intact. Its embedded README records the original handoff, while the repository documentation describes the Git backup. For a new release, assign new artifact names, update download links, build a fresh archive and regenerate the integrity manifest from the intended tracked files. Never include .git, credentials, test fixtures or personal details in a distribution.

# The Patient Journey

An interactive learning scenario about improving outpatient check-in at the fictional Willow Hospital. First you experience the same form twice. Then you lead the project to fix it, investigate unexpected errors and return as the patient.

## Four-act edition

| Act | What the learner does | Narrated screens | Branching questions |
| --- | --- | ---: | ---: |
| 1 · The patient visit | Recognise duplicate entry and learn what Lean calls overprocessing | 7 | 1 |
| 2 · Plan the pilot | Read baseline data, agree on a charter and choose a workflow | 7 | 2 |
| 3 · Investigate the results | Inspect pilot outcomes, take a guided Gemba walk and follow the Five Whys | 10 | 2 |
| 4 · Improve and return | Test a Kaizen change through Plan, Do, Check, Act and revisit the clinic | 9 | 3 |
| **Total** | **25 narrated screens on the shortest path** | **33** | **8** |

All people, records and measures are simulated. Enter fictional contact details only. The illustrations and synthetic voices were created with AI assistance.

## Download and edit

- [Full H5P package](dist/downloads/Patient_Journey_4_Acts.h5p) includes content and H5P libraries.
- [Content-only H5P](dist/downloads/Patient_Journey_4_Acts_Content_Only.h5p) uses compatible libraries already installed on the host.
- [Original source archive](Patient_Journey_4_Acts_Source.zip) includes the web experience, both packages and the storyboard.
- [Readable storyboard](STORYBOARD.md) covers dialogue, data and every route. [Storyboard JSON](storyboard.json) contains the scene arrays.

On a GitHub file page use **Download raw file** to save the binary. Import one H5P file into Moodle. See the [Moodle guide](MOODLE.md) for manual editing and [project status](PROJECT_STATE.md) for tests and limitations.

## Run the website

From the repository root run `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist`, then open [the local player](http://127.0.0.1:8000/). Append `#act1`, `#act2`, `#act3` or `#act4` to start at a particular act. Reload the page after changing the fragment.

The standalone website uses [index.html](dist/index.html), [act.js](dist/act.js), ten illustrations and 33 MP3 tracks. The Moodle packages contain native H5P components. See [maintenance notes](MAINTENANCE.md) before changing either edition.

Run `python3 tools/verify.py` from the repository root to check the archived release. [SHA256SUMS](SHA256SUMS) records file integrity.

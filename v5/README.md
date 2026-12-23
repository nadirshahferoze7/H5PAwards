# The Patient Journey · Version 5

[Restore the full H5P from GitHub offline](../RECOVERY.md)

[Play the four acts](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/?rev=59) · [Hosted full H5P export](https://patient-journey-v5-nursing-nf.workspace-290153.chatgpt.site/downloads/Patient_Journey_4_Acts_v5.h5p) · [Content-only export](../dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p)

## What moves

All 34 narrated scenes have a single non-looping video. Learners encounter 26 to 34 of these depending on their decisions. The title screen, decision dialogs and built-in completion page use native H5P elements. The six-concept recap is the last animated slide. **Finish** leads to the completion page. Only **Replay the journey** starts a new attempt.

| Scenes | Motion and source |
| --- | --- |
| 02, 03, 04, 18, 25, 31 | The nurse moves on a masked relief mesh over [a fixed nursing station](station.png). The original [scene 02 foreground](nurse.webm) includes the voice and VP9 transparency. |
| 01, 14, 17, 19, 20, 26 | Local facial layers animate the receptionist, director, IT colleague and returning patient. The [mouth contours](dialogue.h) follow the painted lip edges. The [scene-specific gestures](accents.h) restore the director’s hand in 14, add a single nod and a slight change in posture in 19, and let the patient straighten her neck in 20. Both seated characters keep a fixed outer silhouette. |
| 11 | The active speaker changes from reception to nursing to IT. The IT speaker has her own jaw movement and mouth opening during her turn. The narrator asks the final question. |
| 07, 14, 32 | Bars for check-in time, errors and satisfaction accompany the native comparison tables. |
| 23, 27, 29, 30 | Five Whys, the four PDCA steps and the address comparison each have a timed visual cue. |
| 33 | The team blinks and a soft light moves around the award. |
| Other narrated screens | A moving marker connects the roles, steps or handoffs mentioned in the narration. |

The camera is fixed. [perform.cpp](perform.cpp) uses hand-timed mouth poses for the first nursing line. For later dialogue [motion.py](motion.py) estimates mouth opening and rounding from speech energy in different frequency bands. This approximates syllables. [animate.cpp](animate.cpp) isolates the eyes, eyebrows and mouth. [graphics.h](graphics.h) draws the diagrams and award highlight. Graphics and speech are composited into MP4 for cross-player compatibility. Each character or chart can be revised in source. In Moodle, replace the corresponding Video element. Keep the text, fields, answers and choices editable as H5P elements.

## Narrated opening

Scene 00 combines the purpose and the welcome. Run `bash v5/intro.sh` before rendering 00 to rebuild the narration from complete sentences in tracks 00 and 07. The web player opens directly on this slide. In H5P, **Start with narration** opens it from the native cover.

## Build from the repository root

The committed clips are enough to rebuild the full export. The [offline restore scripts](../RECOVERY.md) reproduce the original archive directly from the saved parts. Python 3 rebuilds both exports from the frozen 4.1 package and the new media. Run the following commands before serving the local download page.

```sh
python3 v5/course.py
python3 verify.py
python3 v5/check.py
sha256sum -c v5/exports.sha256
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local player](http://127.0.0.1:8000/). The player supports #act1 to #act4, #nurse and #ending. It uses still posters and the original MP3s for devices requesting reduced motion. The H5P player uses the controls on the embedded video. Browser policies can require manual playback.

The full check requires NumPy and FFmpeg. It decodes every video, compares the voice to the original MP3, samples a stationary part of the background and checks for motion. Both exports must match on every content file. The route checker compares all paths to the baseline, including the six learning points and the final stop. Use `python3 v5/check.py --fast` to skip media decoding. Archive checksums apply to the supplied release. Recompression with different library versions can change file hashes.

## Change an animation

Free build tools include Bash, Python 3, NumPy, C++17 with OpenMP, Cairo 2, DejaVu Sans and FFmpeg with libx264, libvpx and libopus. The scripts use Linux, little-endian pixels and the Cairo runtime library. No external rendering or voice API is needed.

```sh
# Regenerate the approved nurse introduction only.
bash v5/render.sh
# Regenerate the other 33 scenes, or pass selected IDs such as 11 14 24.
python3 v5/motion.py
# Export a lossless static PNG and the separate transparent motion pass for scene 11.
bash v5/layers.sh 11 /tmp/willow
# Repackage and test after any edit.
python3 v5/course.py
python3 v5/check.py
```

Use scene numbers 0–33 without leading zeros for the layer export. The MKV contains silent FFV1 video with straight alpha. Place it over the same-sized PNG with no translation or scale. The nurse has a full cutout, while fixed portraits use localized facial overlays on the original still. Use the original MP3 for sound. Scene 02 has 300 ms of lead-in and runs at 30 fps. Other shots start at zero and run at 24 fps. If the meeting audio changes, retime the handoffs in both C++ sources. New artwork needs new facial landmarks.

The original [nursing excerpt](../dist/downloads/Nursing_Station_v5.h5p) and its builder [package.py](package.py) are retained for comparison. Use [course.py](course.py) for the complete course.

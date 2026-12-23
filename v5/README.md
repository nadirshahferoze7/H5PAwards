# The Patient Journey · Version 5 motion study

At the nursing station, Alex is asked for the same details a second time. The nurse greets Alex, pauses, then explains what the nursing team needs. Watch for the blink during the pause and the change in expression as the nurse waits for an answer.

- [Nursing_Station_v5.h5p](../dist/downloads/Nursing_Station_v5.h5p) includes the H5P libraries and a short Act 1 excerpt. Choose **Meet the nurse**. Use the video controls if autoplay is blocked.
- [nursing-station.mp4](../dist/nursing-station.mp4) is the 4.5-second shot with sound. Only the first nurse line in scene 02 is animated.
- To try it in the full web player, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory dist` from the repository root. Open [the nursing station](http://127.0.0.1:8000/#nurse) and select **Play scene**. The web player uses the original audio and a still when reduced motion is requested.

## Separate layers

- [station.png](station.png) is a clean illustration of the room. The camera, lights and background stay fixed throughout the shot. There are no drifting particles.
- [nurse.webm](nurse.webm) contains the animated nurse and synchronized voice. Open it in a player or editor with VP9 alpha support to see the transparency. Some players display a black background.
- Both layers use the same square framing. Scale the room to 900 × 900 and put the nurse over it at the origin. The web player and H5P use a single precomposed MP4 for consistent playback. To change the room, replace the square PNG and rebuild.
- Run `LAYERS_DIR=/tmp/nursing-layers bash v5/render.sh` to keep the lossless transparent foreground (`nurse.mkv`, FFV1 BGRA, silent) and the matching 900 × 900 background (`room.png`) for editing.

## What stays editable

The H5P excerpt contains five Course Presentation nodes and one branching question. The dialogue beside the video, responses, fictional text fields and Lean quiz are native H5P elements. The nurse’s first line uses a single H5P Video element with audio in its MP4. The expression and movement are rendered into that clip. Replacing the video in Course Presentation updates the performance. Leave the separate narration off for that slide to avoid doubling the voice.

Answer directly to reach the nursing form, or ask why to hear the explanation first. Both routes lead through the form, quiz and explanation of overprocessing. Finish ends the excerpt. The web player continues through the four acts. The two original 4.1 exports remain unchanged.

## Rebuild with free tools

Use Bash, a C++17 compiler with OpenMP, FFmpeg with libx264, libvpx and libopus, and Python 3. From the repository root run the following commands.

```sh
bash v5/render.sh
python3 v5/package.py
python3 verify.py
```

The renderer uses [the original illustration](../dist/2.jpg) as a texture on a shallow 3D surface, with a neck pivot, articulated jaw, and eyelid and mouth shading. The [outline](silhouette.h) isolates the nurse before projection. FFmpeg overlays this moving layer on the same still image for all 135 frames. The cue table in [perform.cpp](perform.cpp) is hand-timed to [the nurse recording](../dist/visit-v3-2.mp3). Times are in milliseconds relative to the original voice track. The render adds 300 ms before the audio. Changes to the line require retiming. The result is 900 × 900 pixels at 30 frames per second. No paid service or external media URL is needed.

The package script extracts scenes 02–06 from the full 4.1 export. It checks the media references, single narration source on the first slide, archive integrity and both routes to Finish. The repository verifier separately checks the original 4.1 packages and shared story data. Use a Moodle practice activity to confirm the local H5P library versions, playback, editor and reporting before a wider rollout.

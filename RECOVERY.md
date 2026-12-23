# Restore The Patient Journey from GitHub

The approved release is **version-5, revision 59**. You can recover the website, both Moodle exports and all production sources without a ChatGPT account or access to the original computer.

[Download the full Version 5 H5P](https://github.com/nadirshahferoze7/H5PAwards/raw/refs/heads/version-5/dist/downloads/Patient_Journey_4_Acts_v5.h5p) for Moodle. It is ready to upload. The steps below are for source recovery or a missing export.

## 1. Get a complete copy

[Download the version-5 ZIP](https://github.com/nadirshahferoze7/H5PAwards/archive/refs/heads/version-5.zip) and extract the whole folder. Open the folder containing this guide. The smaller source ZIPs inside it belong to earlier releases. Developers can also clone the branch.

```sh
git clone --branch version-5 --single-branch https://github.com/nadirshahferoze7/H5PAwards.git
cd H5PAwards
```

## 2. Get the Moodle package

Use **dist/downloads/Patient_Journey_4_Acts_v5.h5p** directly. The 17,342,993-byte file includes the libraries. Skip to step 3 if you also want the website.

### Optional fallback if the full file is missing

Keep the two parts under [recovery](recovery) together. Choose one of the following methods.

- **Windows** — Double-click [RESTORE-V5.cmd](RESTORE-V5.cmd). It uses Windows PowerShell to check the result and selects the file in Explorer.
- **macOS or Linux** — Open a terminal in the extracted folder and run `sh restore-v5.sh`.
- **Manual fallback** — With 7-Zip File Manager, select the .001 file and choose **File → Combine files**. Save to dist/downloads. You can also use the following command in Windows Command Prompt in a fresh copy.

```bat
copy /b recovery\\Patient_Journey_4_Acts_v5.h5p.001+recovery\\Patient_Journey_4_Acts_v5.h5p.002 dist\\downloads\\Patient_Journey_4_Acts_v5.h5p
```

The output is **dist/downloads/Patient_Journey_4_Acts_v5.h5p**. Both scripts check the expected SHA-256 and refuse to overwrite an existing different export. If verification fails, keep your edits and extract a separate clean copy. The [two original digests](v5/exports.sha256) also allow manual verification.

If Moodle already has the required libraries, you can use [the content-only file](dist/downloads/Patient_Journey_4_Acts_v5_Content_Only.h5p) immediately. Upload one complete .h5p file in [Interactive Content (HVP)](MOODLE.md). Never upload individual parts or the GitHub ZIP.

## 3. Run or republish the website

With Python 3, run the following from the project folder. Windows users can replace `python3` with `py -3`.

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local website](http://127.0.0.1:8000/). To publish elsewhere, copy the contents of dist, including downloads and motion, to a static web host. Keep all filenames and folders intact. Test the opening narration, a decision, the recap and both downloads. The old hosted URL is optional.

## 4. Continue editing

- For Moodle edits, keep a duplicate activity. Save and export your revised H5P under a new name. Changes made in Moodle do not automatically update the website or repository.
- For website or animation edits, use [maintenance notes](MAINTENANCE.md), the [scene index](MEDIA.md) and [build instructions](v5/README.md). Work in a separate copy or branch. Rebuilding writes both export files.
- To verify a clean download on Linux, run `sha256sum -c SHA256SUMS`. On macOS use `shasum -a 256 -c SHA256SUMS`. The list covers tracked files except itself. After restoration, also check `v5/exports.sha256` the same way.
- Keep a second copy of the ZIP and both exports outside your GitHub account. For any future release, update the two parts, restore script digests, native snapshots, export checksums and file inventory together.

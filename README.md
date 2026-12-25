# Shaher Masjid Clock

Prayer-times screen for masjid TVs: Ministry of Endowments and Religious Affairs (MARA, Oman) timetable for Al Duqm 2026–2028, athan and iqama countdown, prayer screen, after-prayer adhkar, night mode, themes and settings on the screen (red key on the remote).

| Path | What it is |
|---|---|
| `index.html` | Browser version (GitHub Pages: https://junaibi9.github.io/Masjid-Clock/) |
| `tv/app/` | Samsung TV app project: import this folder into Tizen Studio |
| `tv/sssp_config.xml` | Install file the TV reads, next to `MasjidClock.wgt` |
| `tv/update_sssp.sh` | Writes the .wgt size and version into `sssp_config.xml` |
| `src/` | Page source, timetable and `build.py` (rebuilds `index.html` and `tv/app/index.html`) |

Install address for the TVs, once `MasjidClock.wgt` is uploaded: **https://junaibi9.github.io/Masjid-Clock/tv/**

---

## A. One-time setup on your Mac

1. Install **Tizen Studio** (with IDE) from developer.tizen.org.
2. Open **Package Manager** → *Extension SDK* → install **Samsung Certificate Extension** and **TV Extensions** (latest).
3. Have a **Samsung account** ready (the same kind you use for Samsung apps).

## B. Get each screen's DUID (device ID)

The Samsung certificate only works on the screens listed in it. For each screen (QM65C and QM75C):

1. Connect the screen and the Mac to the same network.
2. On the screen: turn on developer mode / remote management so Tizen Studio can connect (on Tizen 7 signage this is under the **Network** or **Support** menus; menu names vary by firmware).
3. In Tizen Studio: **Tools → Device Manager → Remote Device Manager → +**, enter the screen's IP address, connect.
4. The connected device shows its **DUID** (right-click → *Properties* if not shown). Copy it.

## C. Create the Samsung certificate (once)

1. Tizen Studio → **Tools → Certificate Manager → +**.
2. Choose **Samsung** (not Tizen) → device type **TV** → name it `MasjidClock`.
3. Author certificate: create a new one (keep the password safe).
4. Distributor certificate: sign in with your Samsung account, privilege **Partner** (not Public: signage screens can reject Public certificates when installing through URL Launcher), and add **both DUIDs**.
5. Set this profile as **active**.

To add another masjid's screen later: edit the distributor certificate, add its DUID, rebuild.

## D. Build the app package

1. Tizen Studio → **File → Import → Tizen → Tizen Project** → choose the `tv/app` folder (or create a new *TV → Web → Basic* project and replace its files with the ones in `tv/app`).
2. Right-click the project → **Build Signed Package**.
3. Rename the generated `.wgt` to **`MasjidClock.wgt`** and copy it into `tv/`.
4. In Terminal: `sh tv/update_sssp.sh` (writes the exact size into `sssp_config.xml`).
5. Commit and push `tv/MasjidClock.wgt` and `tv/sssp_config.xml` (or send them to Claude to push).

## E. Install on each screen

1. Screen settings: **Time → Auto (network), GMT+4**; turn off **Auto Power Off** and **No Signal Power Off**; set **Display Orientation** (Portrait or Landscape). If that option is greyed out, close the app and switch to an HDMI source first, or use **تدوير الشاشة** in the clock settings.
2. Home → **URL Launcher / Custom App** → **Install Web App** → `https://junaibi9.github.io/Masjid-Clock/tv/`
3. Set **Play via → URL Launcher (Custom App)** so the clock opens on every power-on.
4. Optional: **On/Off Timer** for a nightly rest, and auto power-on after a power cut.

Remote: **red key** opens settings, **Back** or red closes, **up/down** move between fields.

## F. Updating later

1. Change files in `src/` → `python3 src/build.py`.
2. Raise the version in **three** places: `APP_VERSION` in `src/build.py`, `version="…"` in `tv/app/config.xml`, then rebuild the signed package.
3. Copy the new `MasjidClock.wgt` into `tv/`, run `sh tv/update_sssp.sh`, push.
4. The screens see the new version in `sssp_config.xml` and reinstall by themselves.

## If install fails ("Unable to download" / "Unable to install")

- `sssp_config.xml` size must be the exact byte size of the uploaded `.wgt` (run `update_sssp.sh` after every build).
- `widgetname` in `sssp_config.xml` and `<name>` in `tv/app/config.xml` must both be `MasjidClock`, and the file must be `MasjidClock.wgt`.
- The version in `sssp_config.xml` must equal `version` in `config.xml`.
- The certificate must be **Samsung** type with the screen's DUID inside; a Tizen-type certificate is a common cause of failure on Tizen 7.
- Check the screen's date and time are correct (signatures are checked against the clock).

Fonts: Noto Kufi Arabic, Alexandria and Amiri, SIL Open Font License, bundled from @fontsource.

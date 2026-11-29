# Release notes for the App Store submission

Version 1.3.1 (build 14, 29 November 2026). Bundle ID `com.comicbookhistorians.ironmeridian`. App name “Iron Meridian”. Codemagic workflow “iOS App Store build”. None of these three changed.

## Building
1. Copy the project over the repository and push to GitHub.
2. In Codemagic, start the workflow “iOS App Store build”. It installs packages, builds the web game into `docs/`, creates the Xcode project, applies `ios-setup/patch_ios.py` (landscape, full screen, home indicator hidden, edge gestures deferred, version and build number) and adds the privacy manifest.
3. The build number comes from Codemagic. The marketing version is `APP_VERSION` in `codemagic.yaml`, now `1.3.1`.

## Two things only you can do before submitting
1. **Support email.** Done: comicbookhistorians@gmail.com is in PRIVACY.md, SUPPORT.md and the in-game Privacy page. Host the two pages (the GitHub file links work) and paste the privacy page’s address into App Store Connect.
2. **Age rating answer for realistic violence.** See the table below. The answer is yours to give, and rule 2.3.6 says it has to be honest.

## App Review checks made for this version
I read Apple’s App Review Guidelines page on 28 November 2026 from the top down to section 5.1.4. I did not read section 5.2 (intellectual property) in that pass, so the notes on names and marks below rest on the checks listed, not on Apple’s wording. I am not a lawyer.

| Rule | What it asks | Where the game stands |
| --- | --- | --- |
| 1.1.2 | Enemies in a game cannot solely target a real government, a real corporation or a specific race, culture or other real entity | The enemy is the Skorvan Union and its member states Zarovia, Kelmark and Tolvarna. All four are invented. No real country, army, flag or leader appears as an enemy. The Credits screen says so |
| 1.1.3 | No encouragement of illegal or reckless use of weapons, no help buying firearms | Weapons are original designs with invented names. Nothing links to a shop |
| Legal (section 5, opening) | Apps that encourage criminal or clearly reckless behaviour are rejected | Every mode in the App Store build is soldier against soldier. Open City, where the player could rob people, is left out (`OPEN_CITY: "0"` in `codemagic.yaml`). The city map stays in campaign mission 7 and in Free play |
| 2.1 | Finished app, no placeholder text, no crashes | The suites pass on both renderers apart from the notes in BUGS.md (B26, B30). The only placeholder left in the project is the support email in the two pages above. It is not inside the app |
| 2.3.1 | No hidden or undocumented features | The test hook only switches on with `?test=1` in a browser address. The app has no address bar, so it cannot be reached there |
| 2.3.6 | Honest age-rating answers | Table below |
| 2.3.8 | Icon, screenshots and previews must suit a 4+ audience even if the game is rated higher | See “Screenshots” below |
| 2.5.2 | Self-contained, no downloaded code | One HTML file inside the bundle. No network requests of any kind |
| 4.1 | No copies of other apps | Original name, story, characters, maps, sounds, music and interface |
| 4.2 | More than a repackaged website | Four game modes plus a practice range and tutorial, a ten-mission story, touch controls, haptics, motion aiming, safe-area layout, offline play |
| 5.1.1 (i) | Privacy policy linked in App Store Connect and inside the app | Inside the app: Main menu > Credits > Privacy. In App Store Connect: paste the address of the hosted PRIVACY.md |
| 5.1.1 (ii) to 5.1.2 | Consent for any data collected | Nothing is collected |

## Names and marks
- The player is Darix Cole, call sign Atlas, of Task Force Meridian. The front line in the story runs along the 97th meridian, which is where the title comes from.
- I searched the web for each invented name on 28 November 2026. “Vostani” turned up as a people in a hobbyist’s fantasy setting and “Dravenia” is one letter from a region in a well-known online role-playing game, so both were dropped. The names now in the game (Skorvan, Zarovia, Kelmark, Tolvarna, Vosk, Tarsk, Skerry Sound, Granite Pass, Port Caldera, Sol Marino, Palo Seco, Hollowpine Ridge, Kestrel Valley) showed no game, film, book or company with the same name in those searches. A web search is not a trademark search. If you want certainty on the title “Iron Meridian” itself, a search of the USPTO register in classes 9 and 41 is the next step.
- Real places appear only as settings (Texas, Houston, California, Washington, Nebraska, New Mexico, Colorado). No real landmark, business, sports team, vehicle maker or gun maker is named or drawn.
- The word “jeep” is a registered mark and no longer appears in anything the player reads. The vehicle is called a scout car.

## App Privacy answers (App Store Connect > App Privacy)
- Data collection: **No, we do not collect data from this app.**
- Tracking: none.
- Privacy policy URL: host PRIVACY.md on the support site and paste that address.
- The bundle carries a privacy manifest: no tracking, no collected data, one required-reason API (UserDefaults, reason CA92.1, the app’s own save).

## Export compliance
`ITSAppUsesNonExemptEncryption` is set to false in Info.plist. The game uses no encryption and makes no network calls.

## Age rating questionnaire (draft answers)
Apple’s scale is 4+, 9+, 13+, 16+ and 18+, worked out from the questionnaire. I am not a lawyer or a ratings body. These are draft answers for you to check against the wording in App Store Connect on the day.

| Question | Draft answer | Why |
| --- | --- | --- |
| Parental controls, age assurance | None | No accounts or purchases |
| Unrestricted web access | No | No browser, no links |
| User-generated content | No | |
| Messaging and chat | No | No online play |
| Advertising | No | |
| Shared location | No | Location is never read |
| Medical or wellness topics, health data | None | “Field dressing” and “trauma kit” are game items |
| Profanity or crude humour | None | |
| Horror or fear themes | None | |
| Alcohol, tobacco or drug use or references | None | |
| Sexual content, nudity | None | |
| Mature or suggestive themes | Infrequent or mild | The story is a war on home soil. Darix sleeps three hours a night and counts the doors in every room. One mission ends with him letting a collaborator walk away |
| Cartoon or fantasy violence | Frequent or intense | Constant combat between low-polygon soldiers, no blood |
| Realistic violence | **Your call. See below** | |
| Prolonged graphic or sadistic realistic violence | None | No blood, no gore, no injury detail, no torture, no executions |
| Guns or other weapons | Frequent | Firearms, grenades and armed vehicles are the core of the game |
| Simulated gambling | None | |
| Gambling, contests | None | |
| Loot boxes | No | Salvage Run cases are found during play. Nothing is bought and no money is involved |

**Realistic violence.** This answer decides the rating. On Apple’s current table, realistic violence gives 13+ when infrequent and 18+ when frequent; cartoon or fantasy violence gives 13+ when frequent. With Open City out of the build, nobody but enemy soldiers can be shot. Soldiers are low-polygon figures, fall as physical bodies, and show no blood, wound or injury. The combat is constant, though, and the setting is a modern war in real American states. Answering “Frequent or intense” cartoon or fantasy violence and “Infrequent or mild” realistic violence gives 13+. Whether that is an honest description of this game is your judgement; Apple can change a rating it disagrees with. You can always set a higher minimum age by hand.

## Screenshots, icon and preview video (rule 2.3.8)
These have to suit a 4+ audience even when the game is rated higher.
- Do not show a weapon aimed at a person. Aim at scenery, a vehicle or a practice target, or lower the weapon.
- Do not show a soldier or civilian falling or lying on the ground.
- Good subjects: the fjord at Skerry Sound from the boat, the Citadel at Vosk from the road, the helicopter over Kestrel Valley, the squad walking a street in Sol Marino, the loadout screen, the story screen.
- Sizes: 6.9 inch (1320 x 2868, landscape) and 6.5 inch sets. Take them on the phone, not from the preview.

## Store listing rules for this game
- Never state or imply 120 FPS. The iPhone web view shows at most 60. Say “up to 60 frames per second”.
- Do not name other games in the description, keywords or screenshots.
- Do not use “Delta Force”, “Call of Duty”, “PUBG” or similar marks anywhere in the listing. REFERENCE.md is an internal note and is not shipped in the app bundle (`docs/` only).
- Do not name a real country as the enemy in the description. The enemy is “the Skorvan Union, an invented power”.
- Suggested subtitle: “Offline military shooter”. Suggested promotional text: “A ten-mission campaign from the Texas coast to the Citadel at Vosk, Frontline battles with 16 soldiers a side, and Salvage Run extraction. All offline against bots.”

## Review notes to paste for Apple
“Iron Meridian is a single-player shooter played entirely on the device against computer-controlled soldiers. It has no account, no network use, no purchases and no ads, and it works in airplane mode. The privacy policy is in the app under Credits > Privacy. The enemy in the story, the Skorvan Union with its member states Zarovia, Kelmark and Tolvarna, is invented. No real country, government, army or person is depicted as an enemy. There is no blood or gore. All sound, music and textures are generated in code. The 3D models are either built in code or CC0 public-domain models listed on the Credits screen.”

## What still needs a real iPhone before release
See the end of WORKLOG.md (“What needs a real iPhone”).

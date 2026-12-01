# Release prep (for pf-release)

Goal: in the morning the user only signs, uploads and clicks submit. Everything else is ready.
You never upload, never create signing keys, never write a password anywhere.

## App identity
- App icon: take `docs/product/assets/icon.svg` (from the designer; if missing, make a simple one
  from DESIGN.md colours). Render a 1024×1024 PNG with whatever works on this Mac
  (`rsvg-convert`, `qlmanage -t -s 1024`, or `sips`), then generate per-platform icons with the
  `flutter_launcher_icons` dev dependency. Android adaptive icon included.
- Splash: `flutter_native_splash` with the DESIGN background colour.
- Version `1.0.0+1` in pubspec.yaml. Display name and bundle/package id from IDEA.md on every platform.

## Builds (in `release/builds/`)
| Platform | Command | Note |
|---|---|---|
| Android | `flutter build appbundle --release` | If IDEA.md gives a keystore path, wire `android/key.properties` (gitignored) to it; otherwise leave the signingConfig ready but unsigned and say so. |
| iOS | `flutter build ios --release --no-codesign` | User archives + signs in Xcode in the morning. |
| macOS | `flutter build macos --release` | Unsigned; user signs + uploads via Xcode. Check sandbox entitlements match the features. |
| Windows | none on this Mac | Make sure `windows/` exists and the `msix` dev dependency + `msix_config` in pubspec are filled, so a Windows PC only runs `dart run msix:create`. |

A build that fails: try one fix that stays in release config; otherwise record the error in
RELEASE.md and continue with the next platform.

## Store listings (`release/store/<store>/listing.md`)
Stores: `play`, `app-store`, `mac-app-store`, `microsoft-store` — only those in IDEA platforms.
Respect limits: Play title 30, short description 80, full 4000. App Store name 30, subtitle 30,
keywords 100 (comma-separated, no spaces), promo text 170, description 4000. Microsoft Store
description up to 10000. Write in every IDEA language. Category, content rating answers, and a
"What's new" for 1.0.

## Screenshots (`release/store/<store>/screenshots/`)
Take them from the emulator/simulator on the best-looking P0 screens with realistic sample data
(no lorem ipsum). Play: phone 1080×1920 or larger. App Store: 6.9" iPhone (1320×2868) from the
largest iPhone simulator. Mac: 2880×1800 or 1440×900 window capture. 4–6 per store.

## Policy and forms
- `release/privacy-policy.md`: plain language, matches what the app really does (data stored where,
  no tracking unless the app has it). Needs a public URL — say so in RELEASE.md.
- Draft answers for Play Data safety, Play content rating, App Store privacy nutrition label and
  age rating, in RELEASE.md, each traced to the code (e.g. "no network calls: grep shows none").

## `release/RELEASE.md`
Fill `templates/RELEASE.md`: per-store checklist with what is ready, what the user must do
(sign, create the store entry, host the policy, upload, submit), and any build that failed.

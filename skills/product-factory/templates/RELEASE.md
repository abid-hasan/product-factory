# Release checklist — <App name> 1.0.0

## Google Play
- [ ] AAB: `release/builds/...` (signed: yes/no)
- [ ] Listing: `release/store/play/listing.md` · Screenshots: `release/store/play/screenshots/`
- [ ] Data safety answers (below) · Content rating answers (below)
- You: create the app in Play Console → upload to Internal testing → fill forms → submit

## Apple App Store (iOS)
- [ ] `flutter build ios --release --no-codesign` passed
- You: Xcode → Product → Archive → sign with Distribution → upload; App Store Connect entry; privacy label

## Mac App Store
- [ ] `flutter build macos --release` passed · entitlements checked
- You: Xcode archive → sign → upload

## Microsoft Store (Windows)
- [ ] `msix_config` filled · You: on a Windows PC run `flutter build windows` then `dart run msix:create`

## Privacy policy
- [ ] `release/privacy-policy.md` — needs a public URL before any store submission

## Form answers (drafts, each traced to code)
### Play Data safety
### Play content rating
### App Store privacy label / age rating

## Failed or skipped

# Bible Study iPhone app

A small app that shows the live site (bible.macdwellings.com) full screen. Site
updates appear on their own; rebuild only when something in this folder changes.
Main site only, not New River.

## Put it on your iPhone (free Apple ID)

1. Open `ios/BibleStudy.xcodeproj` in Xcode 16 or later.
2. Click **BibleStudy** at the top of the left sidebar, then the target, then
   **Signing & Capabilities**. Choose your Apple ID under **Team**. If Xcode says
   the bundle identifier is taken, add something to the end of it.
3. Plug in the iPhone, pick it at the top of the window and press Run.
4. The first time, turn on **Settings > Privacy & Security > Developer Mode** on
   the phone. Then trust your Apple ID under **Settings > General > VPN & Device
   Management**.

Without a paid Apple Developer account the app stops opening after 7 days. Plug
in and press Run again to renew it.

## How it behaves

- Links to other sites open in a Safari sheet; the site itself stays in the app.
- Offline reading uses the site's own service worker, allowed by
  `WKAppBoundDomains` in `Info.plist`.
- Audio keeps playing with the screen locked.
- Push reminders don't work in the app. Keep the Home Screen version for those.
- Don't use WebKit calls whose results come from its Swift library (such as
  `createPDF` with a `Result`): some iOS versions lack it and the app crashes at
  launch.

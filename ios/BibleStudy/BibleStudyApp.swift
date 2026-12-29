import AVFoundation
import SwiftUI

@main
struct BibleStudyApp: App {
    init() {
        // Keep chapter audio playing with the ringer off and the screen locked.
        try? AVAudioSession.sharedInstance().setCategory(.playback, mode: .spokenAudio)
    }

    var body: some Scene {
        WindowGroup {
            SiteView()
                .ignoresSafeArea()
                .background(Color("LaunchBackground").ignoresSafeArea())
        }
    }
}

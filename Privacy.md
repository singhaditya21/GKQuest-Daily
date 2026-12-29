# GKQuest privacy policy

GKQuest for iPhone, iPad and Mac, version 3.1, is developed by Aditya Singh. Updated December 29, 2026.

[Family support](Support.md)

## Your choices

A parent must sign in with Apple before anyone can play. Child PINs work inside the parent’s account. There are no ads, purchases, third-party analytics or tracking. GKQuest does not send your quiz responses or progress to the developer.

The app asks for a learning path and, for school learners, a class from 1 to 12. On a path outside school you may indicate that you are 18 or older. It does not request a date of birth, student ID, school name or phone number. School and other restricted profiles disable external links, sharing and live Wikipedia reports. School editions work offline. Downloads start switched off. Leaving a restricted profile for adult features requires device-owner authentication. This confirms access to the device. It cannot verify age or parental status.

## Sign in with Apple

Apple handles parent sign-in. The device owner approves access to **Settings → Parent account**. GKQuest asks Apple for an app-specific identifier without requesting your name or email. The identifier stays in Keychain, which may sync it across your devices through iCloud. GKQuest checks the credential with Apple when you return. The developer does not receive the identifier. GKQuest uses a hash of it to find the correct local profile.

Signing out removes the identifier from Keychain and may also sign you out on other devices when they sync and check again. GKQuest keeps saved progress on the device when you sign out. To clear a learner’s progress, select that profile and reset progress before signing out. Any earlier guest files remain separate on the device. Removing the app alone may leave Keychain data.

## Family profiles and optional iCloud progress

Family profiles use an animal badge, starting class and app-generated identifier. Registered parents create a separate four-digit PIN for each child. GKQuest stores child PINs in Keychain, separate from quiz saves, backups and progress sync. When iCloud Keychain is enabled, Apple can sync these PINs between your devices even if progress sync is off. A failed-attempt counter stays on that device. Signing out leaves those PINs available for future sign-in to the same family.

The device owner can enable **Sync progress with iCloud** separately on each signed-in device. Apple’s iCloud key-value storage then receives these profile details, a hash of the app-specific account identifier, random device contribution identifiers, scores by topic, study days, counts, up to seven recent days of subject-level answer counts on each contributing device, offline question IDs, bookmarks, mistakes and review scheduling information. These records let the same learner pick up revision on other devices. Guest progress, paused games, writing, exam details, news text and device permissions stay outside this sync feature. On builds with the parent dashboard, the owner can see a summary of each child’s activity. The dashboard uses the family’s existing data and does not send reports to the developer.

Switching sync off stops transfers from that installation. It leaves existing copies in iCloud and on other devices. Resetting progress or importing a history can replace the learner’s synced scores and revision state when sync resumes. This is a logical reset. It does not delete profile badges or guarantee immediate removal of older device records from iCloud. People using the same unlocked app can switch between child profiles. Access to the main profile from a child profile requires device authentication.

## Data on this device

The app stores your path, selected class, preferences, questions played, scores, play dates, bookmarks, missed items, flags, review dates, downloaded news questions, in-progress games, papers, results and writing drafts. The local date and time zone determine your streak and daily challenge. The device’s backup settings may apply. People who share an unlocked app can see the same progress.

Optional reminders are scheduled locally. GKQuest does not register for remote push notifications. Read-aloud uses the system speech synthesizer. Translations for Class 1–12 GK and all five school news levels are bundled. Other questions may use a language pair already installed on your device. The app does not use your microphone. For app lock and changes to family controls, the operating system handles Face ID, Touch ID or passcode verification. GKQuest does not see your biometric data or passcode.

## Current affairs and sources

A Hindi and English edition is included on your device. The device owner can allow school updates with **Settings → Download school editions** and device authentication. You can turn downloads off at any time. On adult paths the **Daily news updates** setting controls automatic updates. When enabled, updates are checked during use, usually at most every four hours or when the date changes in India. Manual checks and retries can also occur.

Every class downloads the same file from GitHub. The app selects the level on the device. GitHub receives network details such as the IP address and request headers. The request includes no name, class, answers or progress. Read the [GitHub privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). The last successful edition and questions needed for saved games and revision can remain on your device.

On eligible adult profiles, daily news updates request the public English Wikipedia Current Events page on first active use each day. Requests may be retried on a later visit. Wikimedia receives network metadata including the IP address and an app user agent. The request contains no quiz responses, profile, bookmarks or progress. See the [Wikimedia privacy policy](https://foundation.wikimedia.org/wiki/Policy:Privacy_policy).

Wikipedia questions are generated on your device. It can retain about a year of reports for revision and older stories associated with a saved question, miss, pause or latest daily result. Turn off **Settings → Daily news updates** to stop automatic checks. **Refresh now** requests the page manually. When you open an external source link, the site’s own privacy practices apply.

## Backup, sharing and support

If you export history in Privacy & backup, you choose the file location. The file is readable and contains scores, dates, offline question IDs, bookmarks, review and attempt history. It excludes news reports, essays, active games, device controls and authentication data. A storage provider you choose may receive the file. Any copies are under your control.

A shared score includes the round title and score. A classroom code can include study settings. You choose recipients in the system share sheet. Flags stay on this device until you decide to email support. If you send email, Aditya Singh receives your address and the details you provide to help with your request. You can request deletion of that correspondence. Avoid sharing sensitive information.

## Removing data

The device owner approves exporting or replacing history and resetting progress. Use **Settings → Reset progress** to clear local history, writing, recent reports and reminders. The bundled edition, level, lock and update preferences remain. Turn off downloads separately to prevent future checks. Remove the local app data separately if the operating system retains it after uninstalling. Delete any exported copies separately and check your device backup settings.

A parent can open **Settings → Parent account → Manage child logins**, select a child and choose **Delete child profile**. To remove the whole family, choose **Settings → Parent account → Delete family account**. Both actions require confirmation and device-owner authentication. A cancelled prompt keeps the data. Family deletion clears this family’s local profiles, progress, PINs and saved sign-in. An account with synced progress needs its iCloud account available. Keep other devices on the same parent and iCloud accounts and allow time for delivery. An offline device may retain a local copy until it reconnects and the app opens again.

A minimal deletion marker remains to stop old devices from adding a deleted profile or family back. This includes a random reset identifier in Keychain and, for shared progress, a marker in the family’s iCloud storage. These markers contain no questions, answers, scores or PINs. Separate exports, device preferences and backups are outside this process.

GKQuest does not retain Apple access or refresh tokens. To revoke Apple authorisation separately, open Settings on iPhone or iPad, or System Settings on Mac. Select your Apple Account, choose **Sign in with Apple**, select **GKQuest** and remove its access. Signing out, resetting scores and turning off sync each leave the account in place.

Contact [singhaditya21@gmail.com](mailto:singhaditya21@gmail.com) with privacy questions.

---
layout: legal
permalink: /lovelynotes/privacy/
canonical_url: https://gettoffee.app/privacy/
title: Privacy Policy
project: Toffee
project_url: https://gettoffee.app/
kind: Privacy
effective_date: 28 December 2026
android: true
description: How Toffee handles boards, photos, accounts and purchases on Android, iPhone and iPad. Learn how to delete your account or contact us.
---

## Summary

This policy covers Toffee and its Home Screen widgets. Read about [Toffee on Android](#android-app), [Toffee on iPhone and iPad](#iphone-ipad) or the [Android launch email](#android). Toffee Studio is a separate, invitation-only website for sticker creators.

[Delete your Toffee account and data](https://gettoffee.app/android/delete-account/) in the Android app or by email.

## 1. Who we are

"We," "us," and "MC Software" refer to **MC Software ltd** ([mcsoftware.dev](https://mcsoftware.dev)), a company registered in England and Wales under company number **16230837**. Contact: [matteo@mcsoftware.dev](mailto:matteo@mcsoftware.dev).

## Toffee on Android
{: #android-app}

This section describes the upcoming public Android app. Accounts, sharing, notifications and purchases apply where those features are enabled. If you use the private beta, see the [Android beta privacy notice](https://beta-toffee-v2.fly.dev/android/privacy.html).

**You can use Toffee without an account.** Your boards, edit history, saved stickers, preferences and widget images stay on your device unless you choose to share or sync them. Signing in does not upload your local boards. [Delete your Toffee account and data](https://gettoffee.app/android/delete-account/) in the app or by email.

### Photos and widgets

You can pick photos or allow camera access to take a picture or scan an invitation. You can change permissions in Android settings. Anyone who can see your Home Screen may see your widgets. When you export an image, the app you choose receives a copy.

### Accounts and sign-in

We use your email address, optional display name, account ID and signed-in sessions to identify you and give you access to your boards. Our email provider delivers sign-in codes. A code expires after 10 minutes. A session expires after 30 days. To review or end sessions, open **Settings**, **Toffee account**, then **Signed-in devices**.

If you sign in with Google or Apple, the provider learns that you used Toffee. We receive a provider ID, an email address (which may be an Apple relay address) and a first name if you share it. We keep the ID with your account and store an encrypted Apple token so we can end the connection when you delete your account. We do not receive your password.

### Online boards

When you choose **Copy to Toffee**, we store a separate copy of the board with its title, settings, text, drawings, sticker references and photos. Changes you make offline can upload when you reconnect. Connections are encrypted in transit. Our service can read synced content to check access, process images and combine edits.

If you ask to join a board, its owner sees your display name. Approved members can view and edit the whole board, save pictures and see names, activity, read status and widget sizes. We use an ID for each member on each board. You can leave a board or remove people from one you own. Leaving does not erase earlier contributions.

### Notifications

If you turn on shared board notifications, we link a delivery address (a Firebase installation ID) to your session. Google Firebase Cloud Messaging uses it to deliver updates. A message tells Toffee to check for changes. It contains no board text, photos or drawings. You can turn off notifications in the app or Android settings.

### Purchases

You can buy or restore purchases without a Toffee account. Google Play handles payment. We do not receive your card details. [RevenueCat](https://www.revenuecat.com/privacy) helps us check access and measure sales. When you open Toffee, even if you are signed out, RevenueCat uses a generated customer ID and receives purchase history and app and device information. It can estimate your country from your IP address. We do not use precise location for this.

To download a paid sticker pack, Toffee sends the product and a Google Play purchase token to our service for verification. If you choose **Connect purchases**, we use a separate billing ID to link eligible purchases to your Toffee account. We keep product and access records, expiry dates and coded purchase references to prevent duplicate claims. For linked packs, we keep an encrypted purchase token to check for refunds. Board members do not receive these records.

### Providers, security and retention

We use hosting, database, private image storage and email providers to run these features. Data may be processed outside the UK. To protect accounts and limit abuse, the service uses coded versions of network and email addresses, sign-in codes and session tokens. The Android app does not show ads or use TelemetryDeck or Firebase Crashlytics.

Your account and online boards remain until deleted. Signing out or uninstalling the app leaves them in place. See [what we delete and what can remain](https://gettoffee.app/android/delete-account/#retention). For a copy of your data, a correction or another privacy request, [contact MC Software](#12-contact).

## Toffee on iPhone and iPad
{: #iphone-ipad}

Sections 2 to 8 describe the iPhone and iPad app that uses iCloud. It has no MC Software account, ads or cross-app tracking. We use TelemetryDeck to count how often people use features and Firebase Crashlytics to find and fix crashes.

Apple stores each canvas in the iCloud account of its owner using CloudKit. In the updated app, the owner approves each new guest before they can join. MC Software cannot see your canvas, your drawings, your photos or who you share them with.

## 2. What Toffee stores

The canvas you make can include:

- **Drawings and handwriting** made with your finger or Apple Pencil.
- **Text** you type on the canvas.
- **Stickers**, including stickers you cut out of your own photos.
- **Photos** you choose to add.
- **Canvas settings**, such as the part of the canvas the widget shows and whether things stay, fade, or the page starts fresh every day.

Toffee keeps a local copy of the canvas and pictures for the widget on your device. The app checks your iCloud account and, for a guest, access to the shared canvas. If Toffee cannot confirm access, the canvas may be unavailable until it can check again. Stickers you save to "Mine" and preferences such as whether you finished the introduction are kept on your device.

With Canvas Plus, Memories keeps snapshots of your canvas on your device. You can turn off daily snapshots or delete individual memories in the app.

When Toffee detects that you have signed out of iCloud or switched Apple Accounts, it clears the widget pictures and closes the previous workspace. Local drawings, Mine and Memories stay in separate storage on the device. Toffee checks the original iCloud account before it can reopen that workspace. For a shared canvas, it also checks that you still have access.

## 3. Sharing a canvas

Keep your iCloud invite link private. In the updated app, anyone with the link can request access. The owner checks each request in Sharing and decides who can join. Approved guests open the same link again to join. Everyone who joins can see and edit the whole shared canvas, including photos and items outside the widget frame. Joining does not add a guest's previous canvas or photos to the group.

Older versions issued direct invitations that the first person to accept could use. Unclaimed direct invitations can still work until the owner updates Toffee and the app successfully cancels them in iCloud. Check Sharing to review who already has access.

To show who is around and keep widgets in step, the app saves participant identifiers, recent activity and widget sizes in the shared canvas. Members can see these shared details.

Everyone on the canvas can see and move a sticker you place there, even if they do not own the pack. Placing a sticker does not unlock the pack for anyone else.

Your name, as shown in iCloud sharing, comes from your Apple Account. When you request access, the owner can also see the email address or phone number that iCloud provides to help identify you.

The owner can remove a guest or stop sharing. Guests can leave. Participants can also save or share pictures outside Toffee. A daily reset, leaving a canvas or deleting an item cannot recall screenshots, exports or copies another person has saved or posted.

## 4. Photos

Toffee uses the system photo picker. The app receives only the photos you pick. It never reads the rest of your photo library. When you turn a photo into a sticker, the subject is cut out on your device. In the updated app, a failed or cancelled cutout adds nothing. Choose Full photo or Keep whole photo to add the entire image. Photos you add to the canvas are saved with the canvas in iCloud and are visible to the people you share it with.

When you save a picture of your canvas, Toffee asks for permission to add it to your photo library. This permission only lets the app add pictures. It cannot read the photos already there. You can also share the picture directly with another app.

## 5. Notifications

Toffee asks for notification permission only when you choose to turn on notifications.

If you allow notifications, iCloud can let you know when someone else changes the shared canvas. Your device can also remind you when the canvas has been empty for a while. You can turn notifications off at any time in Settings.

## 6. Apple iCloud

Toffee needs you to be signed in to iCloud. Storage and sharing are provided by Apple's CloudKit service, and Apple's privacy practices apply to it. Canvas data counts toward your iCloud storage. MC Software does not receive your canvas data from Apple.

## 7. Purchases, usage statistics and crash reports

Canvas Plus (a monthly or yearly subscription) and sticker packs are sold through the App Store. Apple processes the payment, and we never see your payment details.

Toffee uses RevenueCat to unlock and restore your purchases and to measure sales. RevenueCat associates your purchase history with a randomly generated customer ID. See [how RevenueCat handles your data](https://www.revenuecat.com/privacy).

Canvas Plus is a personal subscription. Sharing a canvas does not give others access to your subscription or sticker packs. Toffee checks each person's access through RevenueCat. If you subscribe, Toffee saves the expiry date on your device so the widget can check which sizes are available to you.

The current app does not save your subscription status, expiry date or list of unlocked sticker packs to the shared canvas in iCloud. Earlier versions may have saved this information there. The current app ignores those older records.

### Usage statistics

Toffee uses [TelemetryDeck](https://docs.telemetrydeck.com/articles/apple-app-privacy/) to measure visits, completion of the introduction, sharing invitations, joins and interest in Canvas Plus. Your device converts a device identifier into a code called a hash before sending it to TelemetryDeck and RevenueCat. RevenueCat can use this code to send purchase and subscription events, including the product and price, to TelemetryDeck. This lets us compare pack selections with purchases. We do not send either service your canvas, your name, your Apple Account or the identity of anyone who shares your canvas.

To understand which features people use, Toffee counts button presses and actions such as drawing with each tool, undoing and redoing changes. It adds up those counts on your device and sends a summary to TelemetryDeck when you leave the app or it loses focus. The summary contains totals for each action without the sequence of taps, drawing coordinates, text, photos or search terms.

When you choose a sticker pack in the library or store, the updated app reports the pack ID at most once a day per installation. Sticker buttons share counts by control, so we cannot tell which sticker you tapped or where you placed it. Earlier versions may still report placement totals by pack.

### Crash reports

The Toffee app automatically sends crash reports to Google through [Firebase Crashlytics](https://firebase.google.com/support/privacy). The widget does not use Crashlytics. Reports show which parts of the app were running when it crashed. They include error details, the app version, device model and operating system. Firebase uses installation and session identifiers to help us see how often a crash happens and how many people it affects.

Even when Toffee does not crash, Google receives software version information and counts of diagnostic events that could not be sent. This helps Google understand which versions people use and how reliably the reporting service works.

We do not attach your canvas, Apple Account, purchase history or the hash used for usage statistics to crash reports. After 90 days, Google starts deleting crash traces and the identifiers stored with them in Crashlytics.

### What we do not do on iPhone and iPad

- We do not keep your iCloud canvas on a server we operate.
- The app does not require a separate Toffee account.
- We do not show ads or use advertising SDKs.
- We do not track you across apps or websites.
- We do not sell your data. The app uses Apple, RevenueCat, TelemetryDeck and Firebase Crashlytics as described above.
- The app does not send your canvas, drawings, photos, sticker images or messages to MC Software. We receive information you choose to send us in a support or safety report, as described in section 10.

## 8. Deleting your data

Deleting an item removes it from the active shared canvas as devices sync. Earlier widget images can remain visible until the widget refreshes. Delete saved Memories and photos separately.

When the updated app detects that a guest has left or lost access, it clears that canvas, its widget pictures and its Memories from the guest's device. A device that is offline may only learn of a change when it reconnects. Earlier versions may have kept a separate copy of the canvas. Ending sharing cannot remove those copies or pictures saved outside Toffee.

To remove the canvas from iCloud, open Settings, tap your name, then iCloud and your iCloud storage, choose Toffee and delete its data. Deleting the app removes local data from that device. The canvas remains in iCloud until you delete it there.

## 9. Children's privacy

Toffee is not directed at children under the age of 13. We do not knowingly collect personal data from children.

## 10. Your rights

Under data protection laws including the UK GDPR and EU GDPR, you may have rights to access, correct, delete, and port personal data. On iPhone and iPad, you control your iCloud canvas and MC Software has no access to it. On Android, you can [delete your Toffee account and data](https://gettoffee.app/android/delete-account/). For purchase data held by RevenueCat, or any other question about these rights, contact us at the address below.

### Safety and support reports

If you email us, we receive your email address, message and anything you choose to send. Describe a concern without attaching private pictures or sending an invitation. We use reports to investigate, respond, protect people and meet legal duties. Our legitimate interests include keeping Toffee safe and resolving complaints. We may share necessary details with service providers, advisers, stores or authorities where appropriate. We keep them only while needed for the investigation, any follow-up or legal obligations. You can contact us about your information or [complain to the UK privacy regulator](https://ico.org.uk/make-a-complaint/).

## Android launch email
{: #android}

When you choose **Notify me** on gettoffee.app, you agree to one email when Toffee launches on Android. We count requests to measure interest. We keep your email address, the signup time and the source website in a private list hosted by Neon in London. We do not add you to other marketing lists.

You can [withdraw your request by email](mailto:matteo@mcsoftware.dev?subject=Remove%20me%20from%20the%20Android%20list) at any time. We remove your address when you withdraw. We review the list every 90 days and delete it after sending the launch email or if we cancel the Android version. We keep each request for at most 12 months from the original signup.

## 11. Changes to this policy

If this policy changes, we will publish the new version on this page, at [https://gettoffee.app/privacy/](https://gettoffee.app/privacy/), and update the effective date at the top and the "last updated" date below.

## 12. Contact

Questions, concerns, or complaints about this policy: [matteo@mcsoftware.dev](mailto:matteo@mcsoftware.dev).

---

*This policy was last updated on 28 December 2026.*

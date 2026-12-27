---
layout: legal
permalink: /mapink/privacy/
title: Privacy Policy
project: MapInk
project_url: /mapink/
kind: Privacy
effective_date: 25 December 2026
description: MapInk privacy policy. Local map projects, optional location access, Apple MapKit services, shared trip links, and usage analytics.
---

## Summary

MapInk is a local iPad app for annotating maps. It has no MC Software account system, no MC Software backend, no advertising SDK, and no tracking SDK. Your saved map projects are stored on your device. If you choose to share a trip as a web link, a copy of that trip is stored in Apple's iCloud so anyone with the link can view it. Starting with version 1.1.2, MapInk uses TelemetryDeck to understand how people use its features.

The app uses Apple's MapKit services to display maps, search for places and addresses, and calculate driving or walking directions. Location access is optional and only used to center the map near you.

## 1. Who we are

"We," "us," and "MC Software" refer to **MC Software ltd**, a company registered in England and Wales under company number **16230837**. Contact: [matteo@mcsoftware.dev](mailto:matteo@mcsoftware.dev).

## 2. What MapInk stores on your device

MapInk stores the map projects you create locally in the app's sandboxed storage on your iPad. This can include:

- **Drawn map strokes** and their colors.
- **Pins** you add, including titles, notes, coordinates, and route order.
- **Apple Pencil notes** saved as map-anchored strokes.
- **Saved projects** containing your strokes, pins, and notes.
- **App preferences** such as selected map style, drawing style, and interaction state.

Delete a project in the app and that saved project is removed from local storage. Delete MapInk and the app's local data is removed from the device. If you use iCloud device backups, local app data may be included in backups according to your Apple device settings; those backups are managed by Apple, not MC Software.

## 3. Location

MapInk may ask for Location permission so it can center the map near your current area. Location is optional: you can still use the app by searching for places or panning the map manually.

MapInk does not send your location to MC Software. Map display, place search, and directions are provided by Apple's MapKit services, and Apple's privacy practices apply to those services.

## 4. Apple MapKit services

MapInk uses Apple's MapKit services for:

- Displaying standard, hybrid, and satellite maps.
- Searching for places and addresses.
- Calculating driving and walking routes.
- Showing route distance and estimated travel time.

These services are operated by Apple. MC Software does not receive your map searches, directions requests, or location data from Apple.

## 5. Sharing

If you choose to share an annotated map snapshot, MapInk creates an image from your current map project and opens the standard iPadOS share sheet. You control where that image goes next.

### Shared trip links

You can choose to share a trip as a web link. Nothing is uploaded unless you tap **Create Link**. When you do, MapInk stores a copy of that trip in the public database of MapInk's iCloud container, operated by Apple, using your iCloud account. The copy contains:

- The project name.
- Stop titles, notes, colors, coordinates, order, and trip days or dates.
- Route lines and their lengths, and your drawn map strokes.
- Only if you turn on **Include MapInk File**: the full MapInk project file, so people with the link can download and open it in MapInk.

The link contains a long random identifier. Anyone who has the link can view the trip at mcsoftware.dev and download it as GPX, and it may be passed on to others. The trip page loads the trip directly from Apple's CloudKit service and shows it on Apple Maps (MapKit JS); Apple's privacy practices apply to those services. The page has no analytics or tracking and stores nothing in your browser.

The link keeps working until you remove it. Choose **Stop Sharing Web Link** for that project, or delete the project, and MapInk deletes the copy from iCloud. If your iPad is offline, MapInk retries the next time it can reach iCloud, including from another device signed in to the same iCloud account. MapInk keeps a list of which projects you have shared, linked to their random identifiers, in your device storage and your iCloud key-value storage so it can do this. MC Software does not see your iCloud account details.

## 6. Usage analytics

We use TelemetryDeck GmbH, based in Germany, to understand which MapInk features people use and where they stop in common workflows. This helps us improve features such as search, trip planning, and map sharing.

TelemetryDeck receives fixed event labels for actions in the app, a hashed device identifier, and app and device information such as app version, operating system version, device model, and language. The identifier lets us count usage across sessions. The analytics contain no map content, precise location, search terms, project names, or purchase account identifiers. TelemetryDeck's mobile analytics do not store IP addresses.

We use these signals for product analytics. They are not used for advertising or tracking across other companies' apps and websites. See [TelemetryDeck's privacy information](https://telemetrydeck.com/faq/) for how its service handles the data.

### Lifetime unlock

When you buy or restore the lifetime unlock, Apple processes the purchase. We use RevenueCat to verify your receipt, restore access, and understand purchase activity. RevenueCat processes purchase information using an app-generated identifier. See [RevenueCat privacy information](https://www.revenuecat.com/privacy) for its data handling.

### What we do not do

- We do not operate a server for MapInk. Shared trip links are stored in Apple's iCloud, not on an MC Software server.
- We do not create user accounts.
- We do not include advertising or tracking SDKs.
- We do not sell, rent, or share your data with advertisers.
- We do not receive your saved projects, pins, notes, or sketches, except a trip you choose to publish as a web link, which is readable by anyone with the link.

## 7. Children's privacy

MapInk is not directed at children under the age of 13. We do not knowingly collect personal data from children.

## 8. Your rights

Under data protection laws including the UK GDPR and EU GDPR, you may have rights to access, correct, delete, and port personal data. Contact us using the address below about these rights. Analytics are associated with a hashed identifier instead of a name or account, so we may be unable to identify which events are yours. Data stored locally by the app is under your control on your device. You can remove a shared trip link at any time from the app.

## 9. Changes to this policy

If this policy changes, we will update the effective date at the top of this page and publish the new version at [https://mcsoftware.dev/mapink/privacy](https://mcsoftware.dev/mapink/privacy). Material changes will be communicated through an in-app notice when appropriate.

## 10. Contact

Questions, concerns, or complaints about this policy: [matteo@mcsoftware.dev](mailto:matteo@mcsoftware.dev).

---

*This policy was last updated on 25 December 2026.*

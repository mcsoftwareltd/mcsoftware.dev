---
layout: default
store_gallery: true
permalink: /lovelynotes/
canonical_url: https://gettoffee.app/
title: "Toffee: sticky note widget for iPhone, iPad and Android"
description: Toffee is a sticky note widget for up to six people. Leave each other handwritten notes, doodles and photo stickers, or keep a scrapbook of your own.
---

<script>
  // Keep existing deep links like #demo and the no-script product page available.
  if (!window.location.hash) window.location.replace({{ page.canonical_url | jsonify }});
</script>

{% assign project = site.data.projects | where: "slug", "lovelynotes" | first %}
{% assign demo = site.data.store_media[project.slug].demo %}
<section class="product-hero">
  <div class="container product-hero__layout">
    <div>
      <div class="product-hero__icon">
        <img src="{{ project.icon | relative_url }}" alt="Toffee app icon, a wrapped sweet with a white heart on blue graph paper">
      </div>
      <h1 class="product-hero__title">{{ project.name }}</h1>
      <p class="product-hero__tagline">{{ project.tagline }}</p>
      <p>{{ project.description }}</p>
      <a class="project-card__link" href="{{ project.external_url }}">Visit gettoffee.app <span aria-hidden="true">↗</span></a>
      <p>Choose your device and send the email to request a beta invite. For Android, use your Google Play address. Pre-registration for the full release is separate.</p>
      {% include store_badges.html project=project %}
      <a class="project-card__link" href="https://beta-toffee-v2.fly.dev/android/privacy.html">Android beta privacy notice</a>
    </div>
    <video id="demo" class="product-hero__demo" controls playsinline preload="none"
           width="1080" height="1920" poster="{{ demo.poster | relative_url }}"
           src="{{ demo.src | relative_url }}"
           aria-label="Toffee demo. A friend sees your good luck note on their widget and draws a heart back.">
      <a href="{{ demo.src | relative_url }}">Watch the Toffee demo</a>
    </video>
  </div>
</section>

<section class="product-store-previews container" aria-label="App previews">
  {% include app_screenshots.html slug=project.slug context="product" %}
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">What it does</p>
    <h2 class="product-section__title">Say good morning with a doodle.</h2>
    <div class="product-section__body">
      <p>Leave a handwritten note beside a coffee cup sticker for your partner. They can draw a heart around it and add a photo of the cat. Their reply shows up on your widget.</p>
      <p>On iPhone and iPad, invite up to five people through iCloud, or keep the page as your own scrapbook.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Feature highlights</p>
    <h2 class="product-section__title">Make the page yours.</h2>
    <div class="product-section__body prose">
      <ul>
        <li><strong>Draw and write</strong> with your finger or Apple Pencil. Type a note, pick a paper colour and move things around.</li>
        <li><strong>Turn photos into stickers.</strong> Cut out the subject, add an outline or give it a holographic shine that moves as you tilt your phone.</li>
        <li><strong>Frame your widget.</strong> Choose which part of the canvas to show, from a small square to a whole iPhone Home Screen or a wide widget on iPad.</li>
        <li><strong>Choose how long notes stay.</strong> Keep everything, let each note fade away or start with a fresh page every morning.</li>
        <li><strong>Save a picture</strong> of the canvas or just the widget to Photos, or share it as a Story or a post.</li>
      </ul>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Canvas Plus</p>
    <h2 class="product-section__title">Canvas Plus is per person.</h2>
    <div class="product-section__body">
      <p>Everyone can draw together for free. The free version includes the medium widget, basic drawing tools and Basics stickers. A monthly or yearly Canvas Plus subscription unlocks extra features for the subscriber only.</p>
      <p>Plus unlocks every widget size, all the brushes, standard sticker packs and pictures without a watermark. It also includes Memories, which saves a snapshot on your device each day the canvas changes. Some sticker packs are sold separately.</p>
      <p>Manage or cancel Canvas Plus in your Apple Account settings. Purchases can be restored from the Plus screen in the app.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Requirements</p>
    <h2 class="product-section__title">What you need on iPhone and iPad.</h2>
    <div class="product-section__body prose">
      <ul>
        <li>iPhone or iPad running iOS or iPadOS 26.4 or later.</li>
        <li>Each person signs in to iCloud with their own Apple Account.</li>
      </ul>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Support</p>
    <h2 class="product-section__title">Using Toffee on iPhone and iPad.</h2>
    <div class="product-section__body prose">
      <p><strong>Sign in to iCloud.</strong> Toffee keeps your canvas in iCloud. If prompted, sign in to iCloud in Settings, then open the app again.</p>
      <p><strong>Add the widget.</strong> Touch and hold an empty spot on your Home Screen. Tap Edit, then Add Widget. Search for Toffee and choose the medium size to start.</p>
      <p><strong>Invite someone.</strong> Tap the canvas name, choose Share this canvas, then Share invite link. Each guest opens the link to request access. Check each request in Sharing. Once you approve someone, they open the same link again to join.</p>
      <p><strong>Join a canvas.</strong> Everyone who joins can see and edit the whole shared canvas. Joining does not add your existing notes or photos to it.</p>
      <p><strong>Refresh the widget.</strong> The system decides when widgets refresh, so changes can take a little while to appear. Open the app to check for updates.</p>
      <p><strong>Stop sharing.</strong> Tap the canvas name, then Sharing. The owner can remove a guest or stop sharing with everyone. Guests can leave. Once the updated app detects that access has ended, it clears the shared canvas and its Memories from the guest's device. Saved pictures and screenshots are separate.</p>
      <p>For anything else, <a href="mailto:{{ site.email }}">email support</a>.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <div class="product-section__body product-section__body--subtle-links">
      <p>
        <a href="{{ project.external_url }}">Toffee website</a> &nbsp;·&nbsp;
        <a href="{{ project.artist_dashboard }}" rel="noreferrer">Artist dashboard</a> &nbsp;·&nbsp;
        <a href="{{ '/lovelynotes/privacy/' | relative_url }}">Privacy policy</a> &nbsp;·&nbsp;
        <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Terms of use</a> &nbsp;·&nbsp;
        <a href="mailto:matteo@mcsoftware.dev">Support</a>
      </p>
    </div>
  </div>
</section>

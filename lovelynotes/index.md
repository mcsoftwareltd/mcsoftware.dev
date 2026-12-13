---
layout: default
store_gallery: true
permalink: /lovelynotes/
title: Stickers Together - Shared note widget for iPhone and iPad
description: Share a sticky note on your Home Screens. Leave each other handwritten notes, doodles and stickers made from photos, or keep a scrapbook of your own.
image: /assets/images/lovelynotes/icon.png
---

{% assign project = site.data.projects | where: "slug", "lovelynotes" | first %}
{% assign demo = site.data.store_media[project.slug].demo %}
<section class="product-hero">
  <div class="container product-hero__layout">
    <div>
      <div class="product-hero__icon">
        <img src="{{ project.icon | relative_url }}" alt="{{ project.name }} app icon">
      </div>
      <h1 class="product-hero__title">{{ project.name }}</h1>
      <p class="product-hero__tagline">{{ project.tagline }}</p>
      <p>{{ project.description }}</p>
      {% include store_badges.html project=project %}
    </div>
    <video id="demo" class="product-hero__demo" controls playsinline preload="none"
           width="1080" height="1920" poster="{{ demo.poster | relative_url }}"
           src="{{ demo.src | relative_url }}"
           aria-label="Stickers Together demo. Pick a heart sticker, place it beside a note, underline the message and see the updated Home Screen widget.">
      <a href="{{ demo.src | relative_url }}">Watch the Stickers Together demo</a>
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
      <p>Stickers Together puts the same page on two Home Screens. Leave a handwritten note beside a coffee cup sticker for your partner. They can draw a heart around it and add a photo of the cat. Their reply shows up on your widget.</p>
      <p>Invite one person through iCloud, or keep the page as your own scrapbook. There is no extra account to set up.</p>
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
    <h2 class="product-section__title">Free to start, Plus for both of you.</h2>
    <div class="product-section__body">
      <p>The medium widget, basic drawing tools and Basics stickers are free. One monthly or yearly Canvas Plus subscription covers both people on a shared canvas.</p>
      <p>Plus unlocks every widget size, all the brushes, standard sticker packs and pictures without a watermark. It also includes Memories, which saves a snapshot on your device each day the canvas changes. Some sticker packs are sold separately.</p>
      <p>Manage or cancel Canvas Plus in your Apple Account settings. Purchases can be restored from the Plus screen in the app.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Requirements</p>
    <h2 class="product-section__title">What you need.</h2>
    <div class="product-section__body prose">
      <ul>
        <li>iPhone or iPad running iOS or iPadOS 27.2 or later.</li>
        <li>Signed in to iCloud. Sharing needs a second person with their own Apple Account.</li>
      </ul>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Support</p>
    <h2 class="product-section__title">Using Stickers Together.</h2>
    <div class="product-section__body prose">
      <p><strong>Sign in to iCloud.</strong> Stickers Together keeps your canvas in iCloud. If prompted, sign in to iCloud in Settings, then open the app again.</p>
      <p><strong>Add the widget.</strong> Touch and hold an empty spot on your Home Screen. Tap Edit, then Add Widget. Search for Stickers Together and choose the medium size to start.</p>
      <p><strong>Invite someone.</strong> Tap the canvas name, choose Share this canvas and send the invitation. They can open it on their iPhone or iPad to join.</p>
      <p><strong>Refresh the widget.</strong> The system decides when widgets refresh, so changes can take a little while to appear. Open the app to check for updates.</p>
      <p><strong>Stop sharing.</strong> Tap the canvas name, then Sharing. The owner can stop sharing there, and the other person can leave the canvas. Each of you keeps a copy.</p>
      <p>For anything else, write to <a href="mailto:matteo@mcsoftware.dev">matteo@mcsoftware.dev</a>.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <div class="product-section__body product-section__body--subtle-links">
      <p>
        <a href="{{ '/lovelynotes/privacy/' | relative_url }}">Privacy policy</a> &nbsp;·&nbsp;
        <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/" rel="noopener">Terms of use</a> &nbsp;·&nbsp;
        <a href="mailto:matteo@mcsoftware.dev">Support</a>
      </p>
    </div>
  </div>
</section>

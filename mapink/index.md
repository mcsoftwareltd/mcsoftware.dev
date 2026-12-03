---
layout: default
store_gallery: true
permalink: /mapink/
title: MapInk — Draw and plan on real maps
description: Plan trips and draw on real maps with pins, routes, and handwritten notes on iPhone and iPad. Start free with five map items.
---

<section class="product-hero product-hero--mapink">
  <div class="container product-hero__layout">
    <div>
      <div class="product-hero__icon">
        <img src="{{ '/assets/images/mapink/icon.png' | relative_url }}" alt="">
      </div>
      <h1 class="product-hero__title">MapInk</h1>
      <p class="product-hero__tagline">Draw your next trip on a real map.</p>
      <p>Pin your stops, sketch routes, and share the finished map from your iPhone or iPad.</p>
      {% include product_downloads.html slug="mapink" %}
      <p class="product-hero__offer">Try up to five map items free. Unlock unlimited items with a one-time purchase.</p>
    </div>
    <img class="product-hero__trip" src="{{ '/assets/store/mapink/02.webp' | relative_url }}"
         width="825" height="1100" alt="MapInk travel planner showing a six-stop trip from New York to Los Angeles">
  </div>
</section>

<section class="product-store-previews container" aria-label="App previews">
  {% include app_screenshots.html slug="mapink" context="product" %}
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">What it does</p>
    <h2 class="product-section__title">A map canvas for iPhone and iPad.</h2>
    <div class="product-section__body">
      <p>MapInk turns Apple Maps into a visual planning surface. Search for a place, drop pins, sketch paths, and write notes with your finger or a compatible Apple Pencil.</p>
      <p>Use it for trip ideas, field notes, route sketches, meeting points, lessons, or any plan that makes more sense when you can draw over real places.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Feature highlights</p>
    <h2 class="product-section__title">Pins, routes, ink, and projects.</h2>
    <div class="product-section__body">
      <ul>
        <li><strong>Draw on the map</strong> — sketch freehand lines and see useful distance labels.</li>
        <li><strong>Add places</strong> — search places and addresses, then save them as titled pins with notes.</li>
        <li><strong>Plan routes</strong> — calculate driving or walking trips through your saved pins.</li>
        <li><strong>Write on the map.</strong> Handwritten notes stay anchored to the places you mark.</li>
        <li><strong>Save projects</strong> — keep strokes, pins, and Pencil notes together, then reopen them later.</li>
        <li><strong>Share snapshots</strong> — export a clean image of your annotated map.</li>
      </ul>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Privacy</p>
    <h2 class="product-section__title">Your map projects stay local.</h2>
    <div class="product-section__body">
      <p>Your saved projects live on your device. MapInk uses TelemetryDeck for usage analytics and RevenueCat to verify and restore the lifetime unlock.</p>
      <p>Maps, place search, and route calculation are provided by Apple MapKit. Location access is optional and used to center the map near you.</p>
      <p>Read the <a href="{{ '/mapink/privacy/' | relative_url }}">full privacy policy</a>.</p>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <p class="product-section__label">Requirements</p>
    <h2 class="product-section__title">What you need.</h2>
    <div class="product-section__body">
      <ul>
        <li>iPhone with iOS 27.0 or later, or iPad with iPadOS 27.0 or later.</li>
        <li>Draw and write with your finger or use Apple Pencil on a compatible iPad.</li>
        <li>Internet access is required for maps, place search, and route calculation.</li>
        <li>Location permission is optional. You can search or pan the map instead.</li>
      </ul>
    </div>
  </div>
</section>

<section class="product-section">
  <div class="container container--narrow">
    <div class="product-section__body product-section__body--subtle-links">
      <p>
        <a href="{{ '/mapink/privacy/' | relative_url }}">Privacy policy</a> &nbsp;·&nbsp;
        <a href="{{ '/mapink/terms/' | relative_url }}">Terms of service</a> &nbsp;·&nbsp;
        <a href="mailto:matteo@mcsoftware.dev">Support</a>
      </p>
    </div>
  </div>
</section>

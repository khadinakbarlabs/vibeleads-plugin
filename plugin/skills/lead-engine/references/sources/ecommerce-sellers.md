# Ecommerce sellers source guide

Purpose, required input and care points for each Actor, checked 2026-12-27 against public metadata. Apply the [contact-use gate](../contact-use.md) and [source access gate](../access-safety.md) first, then read the live input and price with `apify actors info <exact-id> --input` before a run.

- **Contact and detail switches:** during discovery, set every switch that collects people, emails or phones to false, including those marked “on by default”. Turn one on only for named, qualified businesses under the contact-use gate. Plain detail, such as an event page or a full job text, may be used when the request needs it and the price allows it.
- **Leave alone** settings are not filled in by VibeLeads. Proxy settings stay at the Actor's default and are never changed to get past a refusal. Keys, webhooks and personal-data options stay empty or off. Set a fallback or address-guessing setting to off or none if it is on by default; if that is not possible, use another Actor.
- Check the actual output rows before mapping them. Summary and error rows are not leads.

## Contents

- [shopify-all-in-one-scraper](#shopify-all-in-one-scraper)
- [ecommerce-store-scraper](#ecommerce-store-scraper)
- [woocommerce-product-scraper](#woocommerce-product-scraper)
- [amazon-seller-scraper](#amazon-seller-scraper)
- [amazon-seller-email-scraper](#amazon-seller-email-scraper)
- [etsy-shop-details-scraper](#etsy-shop-details-scraper)
- [tiktok-shop-scraper](#tiktok-shop-scraper)

## shopify-all-in-one-scraper

`khadinakbar/shopify-all-in-one-scraper` · [Store page](https://apify.com/khadinakbar/shopify-all-in-one-scraper)

Read a public Shopify store: products with prices, variants and stock, collections, ratings, reviews, and a store profile with theme, apps and ad pixels.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `scrapeContactInfo`.

## ecommerce-store-scraper

`khadinakbar/ecommerce-store-scraper` · [Store page](https://apify.com/khadinakbar/ecommerce-store-scraper)

Scrape ecommerce products, prices, discounts, variants, stock, images, public reviews and optional AI summaries from Shopify, WooCommerce or any online store.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## woocommerce-product-scraper

`khadinakbar/woocommerce-product-scraper` · [Store page](https://apify.com/khadinakbar/woocommerce-product-scraper)

Scrape public WooCommerce product catalogs for price, stock, rating and category monitoring in competitor or supplier research. Returns normalized product rows with price, availability, reviews and source provenance.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## amazon-seller-scraper

`khadinakbar/amazon-seller-scraper` · [Store page](https://apify.com/khadinakbar/amazon-seller-scraper)

Scrape Amazon sellers — business name, legal address, feedback ratings, rating distribution, and storefront products — from seller IDs, storefront/profile URLs, or product ASINs across 18 marketplaces.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## amazon-seller-email-scraper

`khadinakbar/amazon-seller-email-scraper` · [Store page](https://apify.com/khadinakbar/amazon-seller-email-scraper)

Find published contact emails for Amazon sellers from seller profiles and the sellers' own websites, with source URLs. A contact-stage route.

- Required input: depends on the mode; check the live input.
- Contact and detail switches: `discoverWebsiteEmails` (on by default).

## etsy-shop-details-scraper

`khadinakbar/etsy-shop-details-scraper` · [Store page](https://apify.com/khadinakbar/etsy-shop-details-scraper)

Extract public Etsy shop profiles by URL, shop name or niche keyword.

- Required input: depends on the mode; check the live input.
- Leave alone: `proxyConfiguration`.

## tiktok-shop-scraper

`khadinakbar/tiktok-shop-scraper` · [Store page](https://apify.com/khadinakbar/tiktok-shop-scraper)

Scrape TikTok Shop from a search keyword, product URL, shop URL or category slug, with the input type auto-detected. Returns price, variants, seller, sold count, ratings and reviews.

- Required input: depends on the mode; check the live input.

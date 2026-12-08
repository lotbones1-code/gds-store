#!/usr/bin/env python3
"""Build Google Merchant Center feed for gamedealshop.com (open-box consoles)."""
from xml.sax.saxutils import escape

BASE = "https://gamedealshop.com"
ITEMS = [
    dict(id="ps5-pro", title="PlayStation 5 Pro 2TB Console (Open-Box, Tested)",
         desc="Sony PlayStation 5 Pro with 2TB storage, disc-free. Open-box unit, tested and fully working, includes console, one DualSense controller, HDMI cable and power cable. Ships free from the US in 3-5 days.",
         price="529.00", gtin="711719024538", brand="Sony", mpn="1000050805",
         img="assets/img/ps5-pro/01_front.jpg", extra="assets/img/ps5-pro/02_controller.jpg",
         cat="Electronics > Video Game Consoles > Sony PlayStation 5"),
    dict(id="ps5-slim-disc", title="PlayStation 5 Slim Disc Edition 1TB Console (Open-Box, Tested)",
         desc="Sony PlayStation 5 Slim with 1TB storage and a disc drive. Open-box unit, tested and fully working, includes console, one DualSense controller, HDMI cable and power cable. Ships free from the US in 3-5 days.",
         price="349.00", gtin="711719021452", brand="Sony", mpn="1000049888",
         img="assets/img/ps5-slim-disc/01_front.jpg", extra="assets/img/ps5-slim-disc/02_controller.jpg",
         cat="Electronics > Video Game Consoles > Sony PlayStation 5"),
    dict(id="ps5-slim-digital", title="PlayStation 5 Slim Digital Edition 1TB Console (Open-Box, Tested)",
         desc="Sony PlayStation 5 Slim Digital Edition with 1TB storage, no disc drive. Open-box unit, tested and fully working, includes console, one DualSense controller, HDMI cable and power cable. Ships free from the US in 3-5 days.",
         price="299.99", gtin="711719573371", brand="Sony", mpn="1000039670",
         img="assets/img/ps5-slim-digital/01_front.jpg", extra="assets/img/ps5-slim-digital/02_controller.jpg",
         cat="Electronics > Video Game Consoles > Sony PlayStation 5"),
    dict(id="xbox-series-x", title="Xbox Series X 1TB Console (Open-Box, Tested)",
         desc="Microsoft Xbox Series X with 1TB SSD and 4K Blu-ray drive. Open-box unit, tested and fully working, includes console, one wireless controller, HDMI cable and power cable. Ships free from the US in 3-5 days.",
         price="329.00", gtin="889842640724", brand="Microsoft", mpn="RRT-00010",
         img="assets/img/xbox-series-x/01_front.jpg", extra="assets/img/xbox-series-x/02_controller.jpg",
         cat="Electronics > Video Game Consoles > Microsoft Xbox Series X"),
    dict(id="xbox-series-s", title="Xbox Series S 512GB Console (Open-Box, Tested)",
         desc="Microsoft Xbox Series S with 512GB SSD, all-digital. Open-box unit, tested and fully working, includes console, one wireless controller, HDMI cable and power cable. Ships free from the US in 3-5 days.",
         price="149.00", gtin="196388421343", brand="Microsoft", mpn="RRS-00001",
         img="assets/img/xbox-series-s/01_front.jpg", extra="assets/img/xbox-series-s/02_controller.jpg",
         cat="Electronics > Video Game Consoles > Microsoft Xbox Series S"),
]

def entry(it):
    img = it["img"]
    e = f"""    <item>
      <g:id>{it['id']}</g:id>
      <g:title>{escape(it['title'])}</g:title>
      <g:description>{escape(it['desc'])}</g:description>
      <g:link>{BASE}/{it['id']}.html</g:link>
      <g:image_link>{BASE}/{img}</g:image_link>
      <g:additional_image_link>{BASE}/{it['extra']}</g:additional_image_link>
      <g:availability>in_stock</g:availability>
      <g:price>{it['price']} USD</g:price>
      <g:condition>used</g:condition>
      <g:brand>{it['brand']}</g:brand>
      <g:gtin>{it['gtin']}</g:gtin>
      <g:mpn>{it['mpn']}</g:mpn>
      <g:google_product_category>{escape(it['cat'])}</g:google_product_category>
      <g:identifier_exists>yes</g:identifier_exists>
      <g:shipping>
        <g:country>US</g:country>
        <g:service>Free Shipping</g:service>
        <g:price>0.00 USD</g:price>
      </g:shipping>
      <g:custom_label_0>open-box</g:custom_label_0>
    </item>"""
    return e

def build():
    body = "\n".join(entry(i) for i in ITEMS)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">
  <channel>
    <title>GameDealShop</title>
    <link>{BASE}</link>
    <description>Open-box PS5 and Xbox consoles, tested and ready to ship.</description>
{body}
  </channel>
</rss>
"""

if __name__ == "__main__":
    out = build()
    open("/home/ghost/work/gds/feed.xml", "w").write(out)
    print("wrote feed.xml", len(out), "bytes,", len(ITEMS), "items")

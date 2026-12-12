# E-commerce & Shopify SEO Reference

Adapted from claude-seo `seo-ecommerce` and `seo-shopify` skills for Antigravity.

---

## E-commerce SEO (`seo-ecommerce`)

1. **Product Schema**: `Product`, `Offer` (`price`, `priceCurrency`, `availability`, `priceValidUntil`), `AggregateRating`, `Review`, `MerchantReturnPolicy`, `shippingDetails`
2. **Google Merchant Center & Shopping Graph**: GTIN/MPN/Brand accuracy, price/availability parity between feed and HTML
3. **Category / Collection Pages**: Indexable, unique intro copy (200+ words), clean H1, pagination (`<a href>` + self-canonical)
4. **Faceted Navigation**: Prevent index bloat from filter combinations (`?color=red&size=m&sort=price`) via canonicals, `noindex`, or `robots.txt`
5. **Out-of-Stock Handling**: Keep URLs live (200 OK) with `OutOfStock` schema + alternatives if temporary; 301/410 if permanently discontinued
6. **Product Variations**: Canonicalize color/size variants or give distinct URLs if searched separately

---

## Shopify SEO (`seo-shopify`)

1. **Duplicate Product URLs**: Shopify links to `/collections/<col>/products/<prod>` with canonical to `/products/<prod>`. Update theme templates to link directly to `/products/<prod>` to save crawl budget
2. **Tag & Vendor Pages**: `/collections/<col>/<tag>` and `/collections/vendors?q=...` often create thin duplicate pages — `noindex` or consolidate
3. **Robots.txt Customization**: Use `robots.txt.liquid` only when needed (default blocks `/cart`, `/checkout`, `/admin`, `/search`)
4. **Core Web Vitals**: Audit heavy Shopify apps/scripts (third-party chat, reviews, popups), liquid render-blocking, unoptimized hero images
5. **Shopify Crawler Access**: For stores you administer with a Crawler Access signature, use full sitemap-driven crawl rather than unauthenticated scraping
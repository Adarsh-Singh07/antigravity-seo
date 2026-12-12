# Image SEO & AI Image Generation Reference

Adapted from claude-seo `seo-images` and `seo-image-gen` skills for Antigravity.

---

## Image SEO (`seo-images`)

1. **Format & Compression**: WebP or AVIF preferred over JPEG/PNG; SVG for logos/icons
2. **Dimensions & CLS**: Explicit `width` and `height` attributes on all `<img>` tags; responsive `srcset` + `sizes`
3. **Loading Strategy**:
   - **LCP / Hero image**: `fetchpriority="high"`, **NO** `loading="lazy"`, preload if needed
   - **Below-the-fold images**: `loading="lazy"`, `decoding="async"`
4. **Alt Text**: Descriptive, concise (≤125 chars), natural keywords where relevant; empty `alt=""` for purely decorative images
5. **Filenames**: Descriptive hyphenated names (`red-running-shoes.webp` not `IMG_4821.jpg`)
6. **Image Sitemap & Structured Data**: `ImageObject` in JSON-LD; high-res (≥1200px wide for Google Discover)
7. **Google Images Eligibility**: Crawlable `<img>` tags (avoid CSS `background-image` for content images), not blocked in `robots.txt`

---

## AI Image Generation (`seo-image-gen`)

Use Antigravity's built-in `image-generator` subagent (`invoke_subagent(TypeName="image-generator", ...)`):
- **Hero**: Widescreen (16:9), dramatic, brand-aligned blog header
- **Product**: Clean, studio lighting, white/neutral background
- **Infographic**: Vertical, data-driven visual hierarchy
- **Social / OG**: 1200×630px with readable focal area
- Always convert/optimize generated PNGs to WebP/AVIF and add descriptive `alt` text + filename before publishing.
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple static website for J Vet Clinic (คลินิกและโรงแรมสัตว์ เจ เว็ท พิษณุโลก), a veterinary clinic and pet hotel in Phitsanulok, Thailand. The website is built as a single HTML file with embedded CSS, designed for fast loading and SEO optimization.

## Architecture

- **Single-page application**: All content is in `index.html`
- **No build process**: Plain HTML/CSS/JavaScript - can be served directly
- **SEO-focused**: Optimized for local search (คลินิกสัตว์พิษณุโลก)
- **Mobile-first responsive design**: Uses CSS Grid and Flexbox
- **No external dependencies**: Self-contained with inline CSS

## Key Commands

Since this is a static site with no build process:
- `python3 -m http.server 8000` - Serve locally for testing
- Upload files directly to any static hosting service

## Code Structure

- `index.html` - Main website with embedded styles
- `assets/` - Images directory
  - `logo_jvet.jpg` - Clinic logo
  - `Promo_img1_cropped.jpg` - Main hero image
  - `gallery/` - Image gallery (currently has sample images)
- `download_images.py` - Helper script for downloading Facebook images
- `SEO_TODO.md` - SEO improvement checklist
- `GALLERY_IMAGES_GUIDE.md` - Guide for collecting gallery images
- `robots.txt` - Search engine directives
- `sitemap.xml` - XML sitemap

## Development Notes

### Website Style
- Uses CSS custom properties for consistent theming
- Brand colors: Facebook-style blue `#1877f2` on white. Contact = phone + Facebook page only (no LINE/Messenger links)
- Thai language primary with English where appropriate
- Modern card-based design with subtle shadows

### SEO Implementation
- Structured data (Schema.org) for local business
- Meta keywords in Thai language
- Local optimization for Phitsanulok
- Mobile-friendly design
- Fast loading with minimal assets

### Assets Management
- Images should be compressed before adding
- Use descriptive filenames for SEO
- Include alt text with Thai keywords
- Store in `/assets/` directory

## Important Considerations

1. **Language**: All content should be primarily in Thai, with business name "J Vet Clinic" in English
2. **Local SEO**: Always include location keywords like "พิษณุโลก" when creating new content
3. **Contact Info**: Phone number 094-324-4945 appears multiple times - update all instances if changed
4. **Business Hours**: Daily 9:00-20:00 - maintain consistency
5. **Social Media**: Facebook page at https://www.facebook.com/JVetClinicAndHotel

## Future Development

Based on SEO_TODO.md, planned additions include:
- Service pages (/services)
- Gallery page (/gallery)
- About page (/about)
- Blog for pet care tips (/blog)
- Google My Business integration

## Technology Stack

- **Frontend**: HTML5, CSS3 (vanilla), JavaScript (minimal)
- **Deployment**: Static hosting compatible
- **Fonts**: Google Fonts (Kanit for Thai)
- **Icons**: Emoji-based (no external icon libraries)
- **Images**: JPG format, should be optimized with tools like TinyPNG

## Local Development

1. Serve the site locally: `python3 -m http.server 8000`
2. Open http://localhost:8000 in browser
3. Test on mobile devices using responsive design mode
4. Validate HTML and CSS using browser dev tools

## File Organization

```
jvet-shop-sit/
├── index.html              # Main website file
├── assets/                 # Static assets
│   ├── logo_jvet.jpg      # Clinic logo
│   ├── Promo_img1_cropped.jpg # Hero image
│   └── gallery/           # Gallery images
├── download_images.py      # Image download helper
├── SEO_TODO.md           # SEO checklist
├── GALLERY_IMAGES_GUIDE.md # Gallery image guide
├── robots.txt            # Search engine directives
└── sitemap.xml           # XML sitemap
```

## Testing

- **Cross-browser**: Test in Chrome, Firefox, Safari, Edge
- **Mobile**: Test on iOS Safari and Android Chrome
- **Performance**: Use Lighthouse for performance metrics
- **SEO**: Use Google Search Console for validation
- **Accessibility**: Check screen reader compatibility

## Deployment

- **Static Hosting**: Compatible with any static hosting service
- **CDN**: Assets can be served via CDN for better performance
- **HTTPS**: Ensure HTTPS is enabled for better SEO
- **Compression**: Enable Gzip/Brotli compression on server
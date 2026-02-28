# WEMJEM INC - Hugo Static Site

Professional electrical services website for WEMJEM INC. Built with Hugo static site generator, ready for Cloudflare Pages deployment.

## Project Structure

```
hugo-site/
├── hugo.toml                 # Hugo configuration
├── content/                  # Page content (Markdown)
│   ├── _index.md            # Homepage
│   ├── electrician-coral-springs.md
│   ├── electrician-fort-lauderdale.md
│   ├── fort-lauderdale-electrician.md
│   ├── electrical-contractor-fort-lauderdale.md
│   └── christmas-light-installation.md
├── themes/wemjem/           # Custom theme
│   ├── layouts/_default/
│   │   └── single.html      # Single page layout
│   └── assets/              # CSS, JS, images
└── static/
    └── _redirects           # Cloudflare redirect rules
```

## Features

✅ **SEO Optimized**
- LocalBusiness schema markup
- FAQPage schema on all pages
- Service schema
- Review schema
- Optimized for AI visibility (GEO)

✅ **Conversion Focused**
- Above-the-fold design (headline, trust bar, CTA)
- Phone buttons on every page
- Simple 3-field contact form
- Multiple CTA placements
- Sticky mobile footer

✅ **Fast & Performance**
- Static HTML (no database)
- Minimal CSS/JS
- LCP < 2.5s target
- Core Web Vitals optimized

✅ **Responsive Design**
- Mobile-first approach
- Touch-friendly buttons (48px minimum)
- Optimized for all devices

✅ **Production Ready**
- URL redirects configured
- Schema markup on every page
- Testimonials and FAQs
- Service descriptions

## Local Development

### Prerequisites
- Hugo (v0.100+)
- Git

### Installation

1. Clone or download the project:
```bash
cd hugo-site
```

2. Start Hugo local server:
```bash
hugo server
```

3. Open browser to: `http://localhost:1313`

### Edit Content

All page content is in `content/` folder as Markdown files:
- `_index.md` — Homepage
- `electrician-coral-springs.md` — Coral Springs page
- `electrician-fort-lauderdale.md` — Fort Lauderdale main page
- `fort-lauderdale-electrician.md` — Alternative Fort Lauderdale page
- `electrical-contractor-fort-lauderdale.md` — Contractor page
- `christmas-light-installation.md` — Holiday lights page

Edit any `.md` file to update page content.

### Edit Template

The HTML template is in `themes/wemjem/layouts/_default/single.html`

Common customizations:
- Business info (phone, address) → Update in `hugo.toml` under `[params]`
- Colors → Edit CSS in `<style>` section of `single.html`
- Testimonials → Edit in each page's frontmatter
- FAQ questions → Edit in each page's frontmatter

## Deployment to Cloudflare Pages

### Step 1: Push to GitHub

1. Create GitHub repository (if not already done)
2. Push Hugo site to GitHub:
```bash
git init
git add .
git commit -m "Initial Hugo site"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/wemjem.git
git push -u origin main
```

### Step 2: Connect to Cloudflare Pages

1. Log into Cloudflare Dashboard
2. Go to **Pages**
3. Click **Create Project**
4. Select **GitHub** and authorize
5. Choose your `wemjem` repository
6. Configure build settings:
   - **Build command**: `hugo --minify`
   - **Build output directory**: `public`
   - **Node.js version**: 18
7. Click **Save and Deploy**

### Step 3: Configure Domain

1. In Cloudflare Pages settings
2. Go to **Custom Domains**
3. Add your domain (`wemjem.com`)
4. Follow DNS configuration instructions
5. SSL/TLS is automatic ✅

### Step 4: Verify Deployment

- Site should be live at `https://wemjem.com`
- All 5 pages should be accessible
- Redirects should work (test with `/coral-springs-electrician`)
- Check Core Web Vitals in PageSpeed Insights

## Next Steps After Deployment

### 1. Google Business Profile (GBP)
- Claim your GBP listing
- Fill out all fields (services, hours, photos)
- Link website URL
- Start getting reviews

### 2. Citations & Directories
- Submit to top 50 directories (Yelp, BBB, Yellow Pages, etc.)
- Ensure NAP consistency (Name, Address, Phone)
- Use BrightLocal for citation management

### 3. Analytics Setup
- Add Google Analytics 4 (GA4)
- Set up conversion tracking (phone clicks, form submissions)
- Add CallRail for phone number tracking

### 4. Review Generation
- Set up automated review requests
- Ask customers to leave Google reviews
- Display reviews on website

### 5. Blog & Content Marketing
- Create blog posts around your keywords
- Link blog posts back to service pages
- Target informational queries that feed the buyer journey

### 6. Backlink Building
- Chamber of Commerce membership
- Local sponsorships
- Guest posts on local blogs
- HARO (Help A Reporter Out) for journalist requests

## Content Updates

### Updating Testimonials
Edit any service page's frontmatter:
```yaml
testimonials:
  - author: "Name"
    text: "Their quote here"
```

### Updating FAQ
Edit in frontmatter:
```yaml
faq:
  - question: "Question?"
    answer: "Answer to the question"
```

### Adding New Services
1. Create new `.md` file in `content/`
2. Copy frontmatter from existing page
3. Update `title`, `description`, `slug`, `heroHeadline`
4. Write content
5. Push to GitHub (auto-deploy)

## Performance Optimization

### Check Core Web Vitals
- Use Google PageSpeed Insights: `pagespeed.web.dev`
- Check mobile and desktop scores
- Target: All greens (100% scores)

### Image Optimization
- Compress images before uploading
- Use WebP format when possible
- Lazy load images in content

### Link Building for SEO
- Internal linking: Link service pages to each other
- External: Get backlinks from local sites
- Citations: Submit to directories

## SEO Checklist

- [ ] Google Search Console connected
- [ ] Sitemap submitted to GSC
- [ ] Google Business Profile claimed and complete
- [ ] Schema markup verified (check site with Google Rich Results Test)
- [ ] Core Web Vitals passing (LCP, INP, CLS)
- [ ] Mobile-friendly (check with Mobile Friendly Test)
- [ ] HTTPS enabled (automatic on Cloudflare)
- [ ] All pages indexed (check site:wemjem.com in Google)
- [ ] Review generation started
- [ ] Citations submitted to top directories

## Monitoring & Maintenance

### Weekly
- Check phone call conversions
- Review form submissions
- Monitor page rankings in SEMrush

### Monthly
- Check Google Analytics traffic
- Review new reviews/ratings
- Update blog content if any
- Check for crawl errors in GSC

### Quarterly
- Full SEO audit
- Competitor analysis
- Keyword ranking review
- Technical audit

## Support & Customization

For questions or custom work:
1. Edit content in Markdown files
2. Adjust colors/styling in template CSS
3. Update business info in `hugo.toml`
4. Push changes to GitHub (auto-deploys)

## Technical Stack

- **Static Site Generator**: Hugo
- **Hosting**: Cloudflare Pages
- **DNS**: Cloudflare
- **SSL/TLS**: Cloudflare (automatic)
- **Custom Domain**: wemjem.com

## File Sizes & Performance

- Hugo builds site in milliseconds
- Static HTML = fastest possible load times
- No database = no performance issues
- Bandwidth: Unlimited on Cloudflare

---

**WEMJEM INC** — Licensed Electrical Contractor
Coral Springs & Fort Lauderdale, FL
Phone: 561-537-9405

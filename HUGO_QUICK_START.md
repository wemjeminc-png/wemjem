# Hugo Site - Quick Start Guide

## What You Have

A complete, production-ready Hugo website with:
- **5 service pages** (electrician, contractor, Christmas lights)
- **Schema markup** for SEO (LocalBusiness, Service, FAQ, Review)
- **Responsive design** for mobile & desktop
- **CTA optimization** (phone buttons, forms, trust signals)
- **Ready for Cloudflare Pages** deployment

## Local Preview (Before Deploying)

### Option 1: Using Hugo CLI (Fastest)

1. **Install Hugo** (if not already done):
   - Download from: https://gohugo.io/installation/
   - Add to your PATH

2. **Navigate to the site folder**:
   ```bash
   cd C:\website\hugo-site
   ```

3. **Start local server**:
   ```bash
   hugo server
   ```

4. **Open in browser**:
   ```
   http://localhost:1313
   ```

5. **See all 5 pages**:
   - http://localhost:1313 (Homepage)
   - http://localhost:1313/electrician-coral-springs/
   - http://localhost:1313/electrician-fort-lauderdale/
   - http://localhost:1313/fort-lauderdale-electrician/
   - http://localhost:1313/electrical-contractor-fort-lauderdale/
   - http://localhost:1313/christmas-light-installation/

### Option 2: Skip Preview, Deploy Directly

If you want to skip local preview and deploy straight to production, go to **Deployment** section below.

---

## Customize Your Content

### Edit Business Info

Open: `hugo-site/hugo.toml`

Change these lines to YOUR info:
```
businessName = "WEMJEM INC"
phone = "561-537-9405"
phoneRaw = "+15615379405"
email = "info@wemjem.com"
address = "Coral Springs, FL"
```

### Edit a Service Page

Each page is a Markdown file in `hugo-site/content/`:
- `electrician-coral-springs.md`
- `electrician-fort-lauderdale.md`
- `fort-lauderdale-electrician.md`
- `electrical-contractor-fort-lauderdale.md`
- `christmas-light-installation.md`

**To edit a page**:
1. Open the `.md` file in any text editor
2. Edit the content below the `---` section
3. Save file
4. If Hugo server running, changes appear instantly

**To edit testimonials**:
```yaml
testimonials:
  - author: "Name"
    text: "Their review here"
```

**To edit FAQ**:
```yaml
faq:
  - question: "Question?"
    answer: "Answer here"
```

---

## Deployment to Cloudflare Pages

### Prerequisites
- GitHub account (free at github.com)
- Cloudflare account (free at cloudflare.com)
- Domain name (optional, Cloudflare Pages provides subdomain)

### Step-by-Step Deployment

#### 1. Create GitHub Repository

1. Go to github.com and log in
2. Click **New** (create new repository)
3. Name it: `wemjem` (or anything)
4. Click **Create Repository**

#### 2. Upload Hugo Site to GitHub

**Via Git command line** (recommended):
```bash
cd C:\website\hugo-site

git init
git add .
git commit -m "Initial WEMJEM site"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/wemjem.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

**Via GitHub Desktop** (easier):
1. Download GitHub Desktop: desktop.github.com
2. Drag your `hugo-site` folder into GitHub Desktop
3. Click "Publish repository"
4. Name it `wemjem`
5. Click "Publish Repository"

#### 3. Deploy to Cloudflare Pages

1. Go to **dash.cloudflare.com**
2. Log in (create free account if needed)
3. Click **Pages** (in left sidebar)
4. Click **Connect to Git**
5. Choose **GitHub**
6. Select your `wemjem` repository
7. **Build settings**:
   - Build command: `hugo --minify`
   - Build output directory: `public`
   - Environment: Node.js 18
8. Click **Save and Deploy**

**That's it!** Your site will build and deploy in 1-2 minutes.

#### 4. Get Your Site URL

After deployment completes:
- Your site is live at: `https://YOUR_REPO_NAME.pages.dev`
- Example: `https://wemjem.pages.dev`

#### 5. Connect Your Domain (Optional)

If you own a domain like `wemjem.com`:

1. In Cloudflare Pages project settings
2. Go to **Custom Domain**
3. Add your domain
4. Follow DNS instructions (Cloudflare handles everything)
5. SSL/TLS is automatic ✅

---

## What Happens After Deployment

### Auto-Deploy on Changes

Whenever you update the Hugo site and push to GitHub:
```bash
git add .
git commit -m "Updated services"
git push
```

Cloudflare automatically rebuilds and deploys. Takes 1-2 minutes.

### Updating Pages

1. Edit `.md` files locally
2. Test locally with `hugo server` (optional)
3. Push changes to GitHub
4. Cloudflare auto-deploys

---

## Next: SEO & Lead Generation Setup

### Immediate (Week 1)
- [ ] Claim Google Business Profile
- [ ] Add business info to GBP
- [ ] Set up Google Analytics 4
- [ ] Verify site in Google Search Console

### Short-term (Week 2-3)
- [ ] Submit sitemap to GSC
- [ ] Submit to top 10 directories (Yelp, BBB, Google, etc.)
- [ ] Start review generation campaign
- [ ] Set up phone tracking (CallRail)

### Medium-term (Month 1-2)
- [ ] Create blog content (3-5 posts)
- [ ] Build backlinks (HARO, local partnerships)
- [ ] Monitor keyword rankings
- [ ] Optimize for Core Web Vitals

---

## File Structure Reference

```
C:\website\
├── hugo-site/              ← Main Hugo project
│   ├── content/           ← All page content (.md files)
│   ├── themes/wemjem/     ← Custom theme (HTML, CSS)
│   ├── static/            ← Redirects and assets
│   ├── hugo.toml          ← Config (phone, address, etc.)
│   └── README.md          ← Full documentation
├── PHASE1_BREAKDOWN.md
├── RECOMMENDATIONS_BY_SECTOR.md
└── PHASE1_PAGE_OUTLINES.md
```

---

## Troubleshooting

### "Hugo not found" error
- Install Hugo: https://gohugo.io/installation/
- Add to system PATH

### Pages not showing
- Make sure you're in correct directory: `cd C:\website\hugo-site`
- Run: `hugo server`

### Changes not appearing
- Wait a few seconds (Hugo rebuilds on file save)
- Refresh browser (Ctrl+F5 to hard refresh)

### Cloudflare deployment failing
- Check build log in Cloudflare Pages dashboard
- Make sure `hugo.toml` and all content files are present
- Verify Git repository has all files pushed

---

## You're Ready!

✅ Complete Hugo website with 5 pages
✅ Production-ready for Cloudflare Pages
✅ Schema markup for SEO
✅ Mobile-responsive design
✅ CTA optimized for conversions
✅ Phone tracking ready

**Next**: Deploy to Cloudflare Pages and start generating leads!

Questions? Check `hugo-site/README.md` for full documentation.

---

**WEMJEM INC** — Licensed Electrical Contractor
Coral Springs & Fort Lauderdale, FL | 561-537-9405

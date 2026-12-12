# Site build script

`python3 scripts/build_site.py` (needs `pip install markdown`) regenerates every blog post from `blogs/*.md`, the blog index, the cover images in `blog-covers/`, `sitemap.xml`, and the `<head>` tags of the main pages. To add a post: write `blogs/16-your-post.md` (first line `# Title`), add it to `POSTS` in the script, add a rewrite for `/blog/your-slug` in `vercel.json`, and run the script.

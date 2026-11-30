# Rahul Kesarkar — Personal Portfolio

Personal portfolio website: **https://rahulkesarkar.github.io/**

This repository contains the public-facing personal website. It is intentionally separate from individual project repositories so the portfolio URL stays stable as new projects are added.

## Featured projects

- **[Mosaic — Self-Hosted Multi-Agent AI Data Analyst](https://rahulkesarkar.github.io/projects/mosaic.html)** — the case study opens with the edited 9:46 product walkthrough, followed by 11 project screenshots, architecture, benchmark results, engineering controls and repository links.
- **[AI Job-Matching Agent](https://rahulkesarkar.github.io/projects/ai-job-matching-agent.html)** — a resume-driven job discovery prototype combining eligibility rules, lexical and semantic retrieval, and evidence-grounded analysis.

## Mosaic media and evidence

The Mosaic screenshot gallery is stored at `assets/images/mosaic/` and contains 11 full-resolution PNG captures. The edited H.264/AAC MP4 is distributed as a GitHub Release asset in the [Mosaic project repository](https://github.com/rahulkesarkar/mosaic-self-hosted-multi-agent-ai-data-analyst/releases/tag/mosaic-demo-2026-11-30), rather than as a large Git object in this website repository.

The video is embedded at the top of the [Mosaic case study](https://rahulkesarkar.github.io/projects/mosaic.html), with a direct download link as a fallback.

## Website structure

```text
index.html
assets/
  css/site.css
  js/site.js
  favicon.svg
  images/
    mosaic/                 # 11 Mosaic project screenshots
projects/
  mosaic.html               # Mosaic demo-first case study
  ai-job-matching-agent.html
```

## Local preview

From the repository root, run:

```bash
python3 -m http.server 8767
```

Then open http://localhost:8767.

## Publishing

This is a GitHub Pages user site. Configure the repository's Pages publishing source to deploy from the `main` branch and the root folder (`/`).

## Maintenance

- Keep the website content, styling and scripts in this repository.
- Keep project source code and engineering documentation in their respective project repositories.
- Keep large video files in the project's GitHub Release assets; embed the stable release-download URL on the matching project page.
- Test the homepage, each project page, media playback and relative image links after changes.

# kombuchelada.github.io

The one page to send people to: every project, where to get help, and how to support the
work. Served at <https://kombuchelada.github.io>.

- **Discussions on this repository** are the shared help forum for every project.
- The Sponsor button and default issue links for every repository come from
  [Kombuchelada/.github](https://github.com/Kombuchelada/.github).

Adding a project: add a card to the matching section of `index.html`, and its sitemap to
`robots.txt`: crawlers read robots.txt only at the host's root. Once the project's page is
live, `scripts/bing-submit.py <key-file> <sitemap-url>` submits the sitemap and its pages to
Bing Webmaster Tools, where the site is this whole host.

## The kit

`kit/` is the shared look of every Kombuchelada site: `kit/kombuchelada.css`, the self-hosted
Archivo font (`kit/fonts/`, SIL Open Font License), and two reference pages:

- <https://kombuchelada.github.io/kit/> is the project-page template, with every component.
- <https://kombuchelada.github.io/kit/post.html> is the long-form template for posts and docs.

Each project keeps a copy in its own site, made with `scripts/sync-kit.sh <dest>` (for example
`~/Projects/kombuchelada.github.io/scripts/sync-kit.sh site/kit` from a project checkout). Change
the kit here, then re-run the script in each project; never edit a copy.

`scripts/shoot.sh <page> <out.png> [width] [light|dark]` screenshots a page with headless
Chromium, for checking both color schemes at desktop and phone widths.

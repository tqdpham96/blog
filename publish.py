#!/usr/bin/python3
import os, re, sys, datetime

PRE_HEADER = """

<!DOCTYPE html>
<html lang="en">
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
  // Apply the saved (or system) colour scheme before the page paints
  (function () {
    try {
      var s = localStorage.getItem('colorScheme');
      if (s === 'dark' || (s === null && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
        document.documentElement.classList.add('dark');
      }
    } catch (e) {}
  })();
</script>

"""

HEADER_TEMPLATE = """

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&family=Inter:wght@400;500;600&family=Caveat:wght@500;700&family=Roboto:wght@400;600&family=Roboto+Mono:wght@400;500&display=swap">
<link rel="stylesheet" type="text/css" href="$root/css/main.css">

<script type="text/x-mathjax-config">
<script>
MathJax = {
  tex: {
    inlineMath: [['$', '$'], ['\\(', '\\)']]
  },
  svg: {
    fontCache: 'global',
  }
};
</script>
<script type="text/javascript" id="MathJax-script" async
  src="$root/scripts/tex-svg.js">
</script>

<div id="doc" class="container-fluid markdown-body comment-enabled" data-hard-breaks="true">

<nav class="topbar">
<a class="brand" href="$root/index.html">$sitetitle</a>
<div id="color-mode-switch">
  <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
    <path stroke-linecap="round" stroke-linejoin="round" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z" />
  </svg>
  <input type="checkbox" id="switch" />
  <label for="switch">Dark Mode Toggle</label>
  <svg xmlns="http://www.w3.org/2000/svg" class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
    <path stroke-linecap="round" stroke-linejoin="round" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" />
  </svg>
</div>
</nav>
"""

TOGGLE_COLOR_SCHEME_JS = """
<script type="text/javascript">
  // Keep the switch in step with the scheme applied in <head>, and save changes
  const toggle = document.querySelector('#color-mode-switch input[type="checkbox"]');
  if (toggle) {
    toggle.checked = document.documentElement.classList.contains('dark');
    toggle.onchange = () => {
      document.documentElement.classList.toggle('dark', toggle.checked);
      try { localStorage.setItem('colorScheme', toggle.checked ? 'dark' : 'light'); } catch (e) {}
    };
  }
</script>
"""

RSS_LINK = """

<link rel="alternate" type="application/rss+xml" href="{}/feed.xml" title="{}">

"""

TITLE_TEMPLATE = """

<title> {0} </title>
<header class="post-header">
<h1 class="post-title"> {3} </h1>
{4}
<div class="post-info">
  <span class="post-date">{1}</span>
  <a class="back-link" href="{2}/index.html">&larr; All posts</a>
</div>
</header>
<article class="post-body">

"""

TOC_TITLE_TEMPLATE = """

<title> {0} </title>
<header class="hero">
<h1 class="hero-title"> {0} </h1>
{1}
</header>

"""

INTRO_TEMPLATE = """
<details class="bio">
  <summary class="bio-toggle"><span class="bio-closed">Boring bio, if you want to know about me</span><span class="bio-open">Okay, hide the boring bio</span></summary>
  <div class="intro">
    <div class="avatar" aria-hidden="true">{initial}</div>
    <div class="intro-text">
      <p class="hello">{greeting}</p>
      <p>{about}</p>
    </div>
  </div>
</details>
"""

FOOTER_TEMPLATE = """
<footer class="site-footer">
  <span class="sign-off">Thanks for reading. <span class="sig">{1}</span></span>
  <span><a href="{0}/index.html">All posts</a> &middot; <a href="{2}">Code on GitHub</a> &middot; <a href="{0}/feed.xml">RSS</a></span>
</footer>
</div>
<!-- Cloudflare Web Analytics --><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "3c2f181fdd4a49ca989507fa612701ba"}}'></script><!-- End Cloudflare Web Analytics -->
"""

TOC_START = """

<ul class="post-list">

"""

TOC_END = """ </ul> """

TOC_ITEM_TEMPLATE = """

<li class="post-item">
    <span class="post-meta">{}</span>
    <a class="post-link" href="{}">{}</a>{}
</li>

"""

TWITTER_CARD_TEMPLATE = """
<meta name="twitter:card" content="summary" />
<meta name="twitter:title" content="{}" />
<meta name="twitter:image" content="{}" />
"""


RSS_ITEM_TEMPLATE = """
<item>
<title>{title}</title>
<link>{link}</link>
<guid>{link}</guid>
<pubDate>{pub_date}</pubDate>
<description>{description}</description>
</item>
"""


RSS_MAIN_TEMPLATE = """
<?xml version="1.0" ?>
<rss version="2.0">
<channel>
  <title>{title}</title>
  <link>{link}</link>
  <description>{title}</description>
  <image>
      <url>{icon}</url>
      <title>{title}</title>
      <link>{link}</link>
  </image>
{items}
</channel>
</rss>
"""

def extract_metadata(fil, filename=None):
    metadata = {}
    if filename:
        assert filename[-3:] == '.md'
        metadata["filename"] = filename[:-3]+'.html'
    while 1:
        line = fil.readline()
        if line and line[0] == '[' and ']' in line:
            key = line[1:line.find(']')]
            value_start = line.find('(')+1
            value_end = line.rfind(')')
            if key in ('category', 'categories'):
                metadata['categories'] = set([
                    x.strip().lower() for x in line[value_start:value_end].split(',')
                ])
                assert '' not in metadata['categories']
            else:
                metadata[key] = line[value_start:value_end]
        else:
            break
    return metadata


def metadata_to_path(global_config, metadata):
    return os.path.join(
        global_config.get('posts_directory', 'posts'),
        metadata['date'],
        metadata['filename']
    )


def generate_feed(global_config, metadatas):
    def get_link(route):
        return global_config['domain'] + "/" + route

    def get_date(date_text):
        year, month, day = (int(x) for x in date_text.split('/'))
        date = datetime.date(year, month, day)
        return date.strftime('%a, %d %b %Y 00:00:00 +0000')

    def get_item(metadata):
        return RSS_ITEM_TEMPLATE.format(
            title=metadata['title'],
            link=get_link('/'.join([global_config['posts_directory'], metadata['date'], metadata['filename']])),
            pub_date=get_date(metadata['date']), description=''
        )

    return RSS_MAIN_TEMPLATE.strip().format(
        title=global_config['title'],
        link=get_link(''),
        icon=global_config['icon'],
        items="\n".join(map(get_item, metadatas))
    )




def make_twitter_card(title, global_config):
    return TWITTER_CARD_TEMPLATE.format(title, global_config['icon'])


def defancify(text):
    return text \
        .replace("’", "'") \
        .replace('“', '"') \
        .replace('”', '"') \
        .replace('…', '...') \


def make_header(root_path, global_config):
    return HEADER_TEMPLATE.replace('$root', root_path).replace('$sitetitle', global_config['title'])


def split_title(title):
    # "Technical title (casual subtitle)" -> ("Technical title", "casual subtitle")
    title = title.strip()
    if title.endswith(')') and ' (' in title:
        i = title.rfind(' (')
        return title[:i], title[i+2:-1]
    return title, ''


TOPIC_NAMES = {'llms': 'LLMs'}


def topic_name(category):
    return TOPIC_NAMES.get(category, category.capitalize())


def make_categories_header(categories, root_path, active=None):
    o = ['<nav class="categories"><span class="topics-label">Topics</span>']
    o.append('<a class="chip chip-all{}" href="{}/index.html">All posts</a>'.format(
        '' if active else ' active', root_path))
    for category in categories:
        o.append('<a class="chip{}" href="{}/categories/{}.html">{}</a>'.format(
            ' active' if category == active else '', root_path, category, topic_name(category)))
    o.append('</nav>')
    return '\n'.join(o)


def get_printed_date(metadata):
    year, month, day = metadata['date'].split('/')
    month = 'JanFebMarAprMayJunJulAugSepOctNovDec'[int(month)*3-3:][:3]
    return year + ' ' + month + ' ' + day

def reading_time(text):
    words = len(re.sub(r'<figure[\s\S]*?</figure>', ' ', text).split())
    return ' &middot; {} min read'.format(max(1, round(words / 230)))


def make_toc_item(global_config, metadata, root_path, show_topics=False):
    link = metadata_to_path(global_config, metadata)
    main, sub = split_title(metadata['title'])
    sub_html = '<span class="post-sub">{}</span>'.format(sub) if sub else ''
    if show_topics and metadata.get('categories'):
        sub_html += '<span class="post-topics">' + ''.join(
            '<a class="post-topic topic-{0}" href="{1}/categories/{0}.html">{2}</a>'.format(c, root_path, topic_name(c))
            for c in sorted(metadata['categories'])) + '</span>'
    return metadata['date'][:4], TOC_ITEM_TEMPLATE.format(get_printed_date(metadata)[5:], root_path + '/' + link, main, sub_html)


def join_by_year(items):
    counts = {}
    for year, _ in items:
        counts[year] = counts.get(year, 0) + 1
    out, last = [], None
    for year, html in items:
        if year != last:
            n = counts[year]
            out.append('<li class="year-heading"><span>{}</span><span class="year-count">{} {}</span></li>'.format(
                year, n, 'post' if n == 1 else 'posts'))
            last = year
        out.append(html)
    return ''.join(out)


def make_toc(toc_items, global_config, all_categories, category=None):
    if category:
        title = category.capitalize()
        root_path = '..'
        description = 'Posts filed under {}'.format(title)
    else:
        title = global_config['title']
        root_path = '.'
        description = global_config.get('description', '')
    description_html = '<p class="hero-desc">{}</p>'.format(description) if description else ''
    if not category and global_config.get('about'):
        description_html += INTRO_TEMPLATE.format(
            initial=global_config['title'][:1],
            greeting=global_config.get('greeting', ''),
            about=global_config['about'])

    return (
        PRE_HEADER +
        RSS_LINK.format(root_path, title) +
        make_header(root_path, global_config) +
        TOGGLE_COLOR_SCHEME_JS +
        make_twitter_card(title, global_config) +
        TOC_TITLE_TEMPLATE.format(title, description_html) +
        make_categories_header(all_categories, root_path, category) +
        TOC_START +
        join_by_year(toc_items) +
        TOC_END +
        FOOTER_TEMPLATE.format(root_path, '&mdash; ' + global_config.get('author', ''), global_config.get('repo', '#'))
    )


if __name__ == '__main__':
    # Get blog config
    global_config = extract_metadata(open('config.md'))

    # Special case: '--sync' option
    if '--sync' in sys.argv:
        os.system('rsync -av site/. {}:{}'.format(global_config['server'], global_config['website_root']))
        sys.exit()

    # Normal case: process each provided file
    for file_location in sys.argv[1:]:
        filename = os.path.split(file_location)[1]
        print("Processing file: {}".format(filename))

        # Extract path
        file_data = open(file_location).read()
        metadata = extract_metadata(open(file_location), filename)
        path = metadata_to_path(global_config, metadata)

        # Generate the html file
        options = metadata.get('pandoc', '')

        os.system('pandoc -o /tmp/temp_output.html {} {}'.format(file_location, options))
        root_path = '../../../..'
        total_file_contents = (
            PRE_HEADER +
            RSS_LINK.format(root_path, metadata['title']) +
            make_header(root_path, global_config) +
            TOGGLE_COLOR_SCHEME_JS +
            make_twitter_card(metadata['title'], global_config) +
            TITLE_TEMPLATE.format(metadata['title'], get_printed_date(metadata) + reading_time(file_data), root_path,
                                  split_title(metadata['title'])[0],
                                  '<p class="post-subtitle">{}</p>'.format(split_title(metadata['title'])[1])
                                  if split_title(metadata['title'])[1] else '') +
            defancify(open('/tmp/temp_output.html').read()) +
            '</article>' +
            FOOTER_TEMPLATE.format(root_path, '&mdash; ' + global_config.get('author', ''), global_config.get('repo', '#'))
        )

        print("Path selected: {}".format(path))

        # Make sure target directory exists
        truncated_path = os.path.split(path)[0]
        os.system('mkdir -p {}'.format(os.path.join('site', truncated_path)))

        # Put it in the desired location
        out_location = os.path.join('site', path)
        open(out_location, 'w').write(total_file_contents)

    # Reset ToC
    metadatas = []
    categories = set()
    for filename in os.listdir('posts'):
        if filename[-4:-1] != '.sw':
            metadatas.append(extract_metadata(open(os.path.join('posts', filename)), filename))
            categories = categories.union(metadatas[-1]['categories'])
    categories = sorted(categories)

    print("Detected categories: {}".format(' '.join(categories)))

    sorted_metadatas = sorted(metadatas, key=lambda x: x['date'], reverse=True)
    feed = generate_feed(global_config, sorted_metadatas)

    os.system('mkdir -p {}'.format(os.path.join('site', 'categories')))

    print("Building tables of contents...")

    homepage_toc_items = [
        make_toc_item(global_config, metadata, '.', show_topics=True) for metadata in sorted_metadatas if
        global_config.get('homepage_category', '') in metadata['categories'].union({''})
    ]

    for category in categories:
        category_toc_items = [
            make_toc_item(global_config, metadata, '..') for metadata in sorted_metadatas if
            category in metadata['categories']
        ]
        toc = make_toc(category_toc_items, global_config, categories, category)
        open(os.path.join('site', 'categories', category+'.html'), 'w').write(toc)

    open('site/feed.xml', 'w').write(feed)
    open('site/index.html', 'w').write(make_toc(homepage_toc_items, global_config, categories))

    # Copy CSS and scripts files
    this_file_directory = os.path.dirname(__file__)
    os.system('cp -r {} site/'.format(os.path.join(this_file_directory, 'css')))
    os.system('cp -r {} site/'.format(os.path.join(this_file_directory, 'scripts')))
    os.system('rsync -av images site/')

# Jinyu Cai · Academic homepage

[Live website](https://jinyucai95.github.io/) · [中文维护指南](docs/README-zh.md)

This repository contains my academic homepage at the National University of Singapore.
GitHub Pages builds the site from Markdown and Liquid templates using Jekyll.

## Edit the homepage

| Content | Source |
| --- | --- |
| Section order and redirects | [Homepage](_pages/about.md) |
| Introduction and news | [Bio](_includes/sections/bio.md) · [News](_includes/sections/news.md) |
| Background | [Experience](_includes/sections/experience.md) · [Education](_includes/sections/education.md) |
| Service and resources | [Academic service](_includes/sections/service.md) · [Links](_includes/sections/links.md) |
| Selected publications | [Anomaly detection](_pages/publication/AnomalyDetection.md) · [Clustering](_pages/publication/DeepClustering.md) · [Robust learning](_pages/publication/others.md) |
| Contact details and portrait | [Site settings](_config.yml) · [Photo](images/JinyuCai.jpg) |
| Navigation and styling | [Menu](_data/navigation.yml) · [Homepage styles](_sass/_homepage.scss) · [Mobile navigation](assets/js/navigation.js) |

To add a paper, copy a neighboring entry in the relevant publication file. Keep a blank
line between entries. Link the title to the paper, put the authors in publication order
and use the same `[code]` label for repositories and downloadable archives.
The [publication legend](_includes/publication-nav.html) explains the author symbols.

## Preview and check

With Ruby and Bundler installed, run these commands from the repository root.

```sh
bundle install
./run_server.sh
```

Open [localhost:4000](http://localhost:4000/). Restart the server after editing
`_config.yml`. To check a fresh build, run the following with Python 3 available.

```sh
bundle exec jekyll build
python3 scripts/check_site.py
```

The check runs offline and reports missing page sections, local assets and broken
anchor links. Test the mobile menu at a narrow width after changing the navigation.

## Citation updates

The [Scholar workflow](.github/workflows/google_scholar_crawler.yaml) reads the
`GOOGLE_SCHOLAR_ID` repository secret and writes two JSON files to the
`google-scholar-stats` branch. The [badge](_includes/citation-badge.html) uses
`gs_data_shieldsio.json`. The full profile is available in `gs_data.json`.
The website can build without running the crawler.

## Credits

Based on [AcadHomepage](https://github.com/RayeRen/acad-homepage.github.io) by
Yi Ren and [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes)
by Michael Rose. See the [MIT license](LICENSE) and the notices in the bundled assets.

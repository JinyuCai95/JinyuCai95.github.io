# 蔡锦煜的学术主页

[访问主页](https://jinyucai95.github.io/) · [English](../README.md)

## 日常更新

| 需要修改的内容 | 对应文件 |
| --- | --- |
| 主页各栏目的顺序 | [主页入口](../_pages/about.md) |
| 研究简介、最新动态 | [简介](../_includes/sections/bio.md) · [新闻](../_includes/sections/news.md) |
| 工作经历、教育背景 | [工作](../_includes/sections/experience.md) · [教育](../_includes/sections/education.md) |
| 学术服务、常用资源 | [学术服务](../_includes/sections/service.md) · [链接](../_includes/sections/links.md) |
| 论文列表 | [异常检测](../_pages/publication/AnomalyDetection.md) · [聚类与表示学习](../_pages/publication/DeepClustering.md) · [鲁棒学习与预测](../_pages/publication/others.md) |
| 个人资料、头像 | [站点配置](../_config.yml) · [照片](../images/JinyuCai.jpg) |
| 导航与页面样式 | [菜单](../_data/navigation.yml) · [样式](../_sass/_homepage.scss) · [移动端导航](../assets/js/navigation.js) |

新增论文时，复制同栏目的一个条目，保留条目间的空行。按原文顺序填写作者，
用 † 标记共同第一作者，用星号标记通讯作者。论文标题直接链接到出版页或预印本，
末尾不重复列出 DOI。代码仓库和压缩包都显示为 `[code]`。

## 本地预览

安装 Ruby 和 Bundler 后，在仓库根目录运行以下命令。

```sh
bundle install
./run_server.sh
```

打开 [本地主页](http://localhost:4000/)。修改 `_config.yml` 后需要重启服务。
可以用下面两条命令重新构建并检查站内链接、资源和栏目。

```sh
bundle exec jekyll build
python3 scripts/check_site.py
```

## 引用次数

[自动更新任务](../.github/workflows/google_scholar_crawler.yaml) 从仓库密钥
`GOOGLE_SCHOLAR_ID` 读取学者 ID，向 `google-scholar-stats` 分支写入两份 JSON。
[引用徽章](../_includes/citation-badge.html) 读取 `gs_data_shieldsio.json`。
完整数据保存在 `gs_data.json`。本地预览无需运行爬虫。

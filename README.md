# TVBox · ASMRGay 音频接口

- TVBox 配置地址：`https://wxjy1125-star.github.io/tvbox/tvbox.json`
- 内容：2 个小说站点 + 60 个音频分块站点（合计 25,783 个音频文件）
  - 少妇白洁（叶倩彤演播）：`asmrgay_1.json`，55 集
  - 金麟岂是池中物（叶倩彤演播）：`asmrgay_2.json`，225 集
  - 其余 25,503 个音频来自已抓取的 asmrgay 目录，分布在 `asmrgay_all_001.json` ~ `asmrgay_all_060.json`，每块 500 集，分块清单见 `chunks.json`
- 说明：asmrgay 全站未抓完（已抓 3,086 个目录，约 7,612 个目录未抓取），其余目录后续补齐后可重新生成分块
- 每个站点都只有一个作品，避免静态 JSON 被 TVBox 详情请求取到错误条目
- 自动刷新：`.github/workflows/refresh.yml` 每天刷新两个小说文件（`build_static.py`）
- 全站分块生成：`python3 build_tvbox_all.py <owner>/<repo>`（读取 `/root/workspace/asmrgay_tree.json` 抓取缓存）

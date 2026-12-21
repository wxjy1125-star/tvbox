# TVBox · ASMRGay 音频接口

- TVBox 配置地址：`https://wxjy1125-star.github.io/tvbox/tvbox.json`
- 内容：2 个小说站点
  - 少妇白洁（叶倩彤演播）：`asmrgay_1.json`，55 集
  - 金鳞岂是池中物（叶倩彤演播）：`asmrgay_2.json`，225 集
- 说明：每个站点都只有一个作品，避免静态 JSON 被 TVBox 详情请求取到错误条目
- 自动刷新：`.github/workflows/refresh.yml` 每天刷新两个小说文件（`build_static.py`）

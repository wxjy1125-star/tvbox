# TVBox · ASMRGay 有声小说接口

- TVBox 配置地址：`https://<owner>.github.io/<repo>/tvbox.json`
- 每本书是一个独立站点，各用一个静态 CMS JSON：
  - `asmrgay_1.json`：少妇白洁（55 集）
  - `asmrgay_2.json`：金鳞岂是池中物（225 集）
- 之所以拆开：GitHub Pages 会忽略 `?ac=...&ids=...` 查询串，一份 JSON 里放两本时，TVBox 的详情请求总会取第一条，导致两本书显示成同一本。每本一份独立文件后就不会混淆。
- `asmrgay.json` 是两本合并的备份，仅供查看，配置不再引用。
- 刷新：`python3 build_static.py`（或 GitHub Actions 每天自动跑一次）
- 生成配置：`python3 make_config.py <owner> <repo>`

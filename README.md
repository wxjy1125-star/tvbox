# TVBox · ASMRGay 有声小说接口

- TVBox 配置地址：`https://<owner>.github.io/<repo>/tvbox.json`
- 站点数据：`asmrgay.json`（把列表和详情合并在同一个 CMS v10 JSON 里；GitHub Pages 会忽略 `?ac=...` 查询串，因此 TVBox 的列表和详情请求都会拿到这份完整数据）
- 书单：少妇白洁（55 集）、金麟岂是池中物（225 集）
- 刷新：`python3 build_static.py`（或 GitHub Actions 每天自动跑一次）
- 生成配置：`python3 make_config.py <owner> <repo>`（默认 main 分支）

启用方式：仓库 Settings → Pages → Build and deployment → Source: Deploy from a branch → main / root。

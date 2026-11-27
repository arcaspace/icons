# xPass Site Icons

xPass 桌面端与扩展使用的云端站点富图标库。客户端按需从 CDN 拉取并本地缓存，避免内置进安装包。

## 目录结构

- `icons/<domain>.png`：站点图标（建议 `96×96` 或 `128×128` PNG，按主域名命名，例如 `github.com.png`、`deepseek.com.png`）。
- `aliases.json`：关键词 / 中文别名到域名的映射（例如 `"微信": "wechat.com"`、`"b站": "bilibili.com"`）。
- `index.json`：由 GitHub Actions 自动生成的图标域名索引与别名汇总，客户端据此做域名确认与无网址条目标题匹配。

## 新增或更新图标

1. 将图标文件按域名命名放入 `icons/` 目录（如 `icons/example.com.png`）。
2. 如需通过中文或缩写标题匹配（域名本身无法直接推导的），在 `aliases.json` 补充一条映射即可。
3. 推送到 `main` 分支后，GitHub Actions 会自动重新生成并提交 `index.json`。

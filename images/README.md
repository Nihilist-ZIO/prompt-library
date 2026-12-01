# 配图目录

`gallery.html` 会从这里按文件名找图。

## 命名规则

```
images/<条目编号>.<扩展名>
```

例：

- `images/midjourney-31.jpg`
- `images/renwu-18.png`
- `images/yishu-44.webp`

扩展名依次尝试 `jpg → png → webp → jpeg`，命中即用；都没有就显示占位，不影响选词和复制。

## 注意

- **图片不进 git**（`.gitignore` 已排除 `images/*`，只保留本说明）。原因是版权与体积：库里多数条目来自他人作品，配图归原作者，不适合随仓库分发。
- 自己本地用就直接放进来；想公开分享，请自行确认授权。
- 条目编号在 `PROMPT_MASTER.md` 的锚点里，或 `gallery.html` 卡片左上角的角标都能看到。

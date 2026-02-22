# jimeng-no-watermark

从即梦AI（jimeng.jianying.com）分享链接获取无水印视频下载地址。

## 原理

即梦AI生成的视频，分享链接提供的是带水印版本。但已发布的视频在服务端存有无水印原始文件，通过公开API `get_item_info` 可直接获取无水印的 `origin_video` 下载地址。

流程：分享短链 → 302重定向获取 `item_id` → 调用 `get_item_info` → 返回无水印视频URL

无需登录，无需Cookie。

## 前提条件

视频必须处于**已发布**状态。未发布的草稿无法通过此方式获取无水印版本。

## 安装

```bash
pip install requests
```

## 使用

### 获取单个视频的无水印URL

```bash
python geturl.py https://jimeng.jianying.com/s/fvmYFCv0UVc/
```

### 批量下载

命令行传入多个链接：

```bash
python download.py https://jimeng.jianying.com/s/fvmYFCv0UVc/ https://jimeng.jianying.com/s/xxxxx/
```

或交互式输入（每行一个链接，空行结束）：

```bash
python download.py
```

视频保存在 `downloads/` 目录，文件名为 `{item_id}.mp4`。

## 文件说明

| 文件 | 说明 |
|------|------|
| `geturl.py` | 获取单个分享链接的无水印视频URL |
| `download.py` | 批量下载无水印视频 |

## License

MIT

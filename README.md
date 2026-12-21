# WS 识卡 · 公开资源

[Android 正式版](https://github.com/Xu-Morgen/ws-scan-android/releases/latest) · [五类资源测试版 beta8](https://github.com/Xu-Morgen/ws-scan-android/releases/tag/v1.6.0-beta8) · [data-v3](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/data-v3) · [应用清单](sync.json) · [校验值](SHA256SUMS)

## 全库离线安装

[下载 A 包 · 136 系列 + DEMO（1.87 GB）](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v3/ws-full-v3-A.zip) · [下载 B 包 · 新增或更新的 34 系列（1.91 GB）](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v3/ws-full-v3-B.zip)

- 首次全库安装：依次导入 A、B 两个 ZIP，无需解压或拼接。每份均含完整目录和默认词典，系列内容互补。请预留至少 10 GB 空间，导入时保持前台。已有完整 data-v2（含旧全库 ZIP）只需导入 B。导入可能替换同名资源，不包含收藏和个人卡组。
- 按需下载：在「资源」选择系列，应用按清单下载。170 个系列各有卡文、特征和卡图；与 data-v2 相比，22 个系列补齐特征和卡图，12 个系列更新。沿用未变的 data-v2 分片及 data-v1 示例，旧版地址保留。
- 69,718 条记录，67,272 个不同卡号，67,262 个有识别特征和卡图，44,389 个有中文效果（含模型翻译）。不含 DEMO 统计，非全部卡号均有图片或翻译。
- 对战另见 [效果包](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/effects-v1) 和 [RE0 蓝书策略](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/strategy-v1)。图文库本身不含对战规则和 AI 策略。

SHA-256：
```
addcd1bc60f203821a9a8d80139268f76a3cf16cfa1b68614e2c2733e798b212  ws-full-v3-A.zip
dc886177ebba73dc4fa692f3a861ead6a71171774da1035f7856f4e8451458c0  ws-full-v3-B.zip
```

来源：[BottleNeko WS 系列资料](https://bottleneko.app/ws/series)、本地补译和计算的特征。保留原译者署名。非官方资料，请以原文和官方裁定为准。卡图、卡文、译文和商标权利归各自权利人，不适用代码许可。勘误及权利问题请通过仓库 Issues 联系。


## 分片与版本

应用通过 releases/latest/download/sync.json 获取目录，按 tag 和 asset 定位分片，按长度和 SHA-256 校验。卡效果及 AI 策略由兼容的 APK 内置目录指定，不在图文清单中。摘要不代替签名。旧版 [data-v2 离线包](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v2/ws-full-v2.zip) 和 [示例卡图](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v2/demo.webp) 保留。

[历史卡号与数值版说明](https://github.com/Xu-Morgen/ws-scan-resources/tree/data-v1) · [旧版小包](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v1/ws-catalog-v1.zip)。facts.py 仅用于 data-v1 的卡号与数值投影，不适用于图文包。原创程序和 DEMO 示例采用 [0BSD](LICENSE)。

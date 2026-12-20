# WS 识卡 · 公开资源

[**下载一体化离线包 ws-full-v2.zip**](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v2/ws-full-v2.zip)（1.90 GB） · [Android 社区版](https://github.com/Xu-Morgen/ws-scan-android/releases/latest) · [示例卡图](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v2/demo.webp)

> **扫码建议**：推荐使用 [v1.5.1 或更高版本](https://github.com/Xu-Morgen/ws-scan-android/releases/latest)。点击扫描页顶部的系列名，可输入代码、名称或编号，按新增时间或字母顺序选库。v1.5.0 本地 JVM 测试中，6 张 CPK 实拍照的首选命中为单系列 6/6、全库 2/6。v1.5.1 在 Android 11 模拟器加载全部 149 份索引（含示例），相册识别这 6 张照片首选命中 6/6，部分需人工确认。样本很小，不能代表真机或其他系列表现。

## 使用方法

- **一次导入**：手机下载 ZIP，无需自行解压。在 WS 识卡社区版 v1.5.0 或更高版本的「资源 → 导入离线资源 ZIP」选择该文件。建议下载前留出至少 5 GB 空间，导入时保持前台。完成后可以删除原 ZIP。整包包含默认词典，可能替换同名本地资源；不会导入收藏或卡组。
- **按系列下载**：在「资源」中依次选择基础卡文、识别特征、离线卡图，搜索同一系列代码（例如 CPK）安装。资源仓库应为 `Xu-Morgen/ws-scan-resources`。长文件名是应用自动使用的校验值，无需手动逐一下载。
- **已安装 data-v1**：无需重装 APK。旧版资源页“不含官方卡图或效果译文”的提示针对 data-v1；实际以在线清单为准。导入整包后 v1.5.0 不会记录各卡图分包的下载标记，图片已能查看时不必立即再点卡图“更新全部”。v1.5.1 可在本地核验已导入的卡图，首次核验可能需要一些时间。

## data-v2 · 2026-12-20 快照

这是打包时已有资源的合集，**不是全部卡号都有图片、识别特征或中文翻译**。下表不计附带的 1 张 DEMO 示例卡。

| 项目 | 数量 |
| --- | ---: |
| 有卡文的系列 | 170 |
| 系列内记录 / 不同卡号 | 69,718 / 67,272 |
| 有中文效果的卡号（含模型翻译） | 44,389 |
| 有识别特征及卡图的系列 | 148 |
| 系列内特征 / 去重识别卡号 | 37,111 / 34,993 |
| 离线卡图文件（按文件名去重） | 34,993 |

来源：[BottleNeko WS 系列资料](https://bottleneko.app/ws/series)、本地补译及计算的识别特征。保留原有译者署名。非官方资料，翻译和识别可能有误，请以官方原文和裁定为准。卡图、卡文、翻译及商标的权利归各自权利人，**不适用代码的 0BSD 许可**。勘误或权利问题请通过 [Issues](https://github.com/Xu-Morgen/ws-scan-resources/issues) 联系，注明相关卡号。

整包 SHA-256：`38cf7b19e8b1b034906563b898e5b987e796aa8638cbf93373a4fc8b68e40916`

## 分片和校验

[正式版附件](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/data-v2) · [SHA256SUMS](SHA256SUMS) · [应用清单](sync.json)

data-v2 发布 170 个基础包、148 个识别包、148 个卡图包和一体化 ZIP、sync.json、demo.webp。应用还会沿用 [data-v1](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/data-v1) 的三个 DEMO 分片。应用按 sync.json 的 tag 和 asset 定位文件，下载后核对长度及 SHA-256。整包需自行核对，可用 PowerShell 的 `Get-FileHash .\ws-full-v2.zip -Algorithm SHA256`。散列用于一致性校验，不是独立签名。

[历史卡号与数值版说明](https://github.com/Xu-Morgen/ws-scan-resources/tree/data-v1) · [旧版小包](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v1/ws-catalog-v1.zip)。facts.py 仅用于 data-v1 的卡号与数值投影，不适用于图文包。原创程序和 DEMO 示例采用 [0BSD](LICENSE)。

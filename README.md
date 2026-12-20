# WS 识卡 · 公开资源

[Android 社区版与源码](https://github.com/Xu-Morgen/ws-scan-android) · [一键离线包](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v1/ws-catalog-v1.zip) · [示例卡图](https://github.com/Xu-Morgen/ws-scan-resources/releases/download/data-v1/demo.webp) · [版本附件](https://github.com/Xu-Morgen/ws-scan-resources/releases/tag/data-v1)

## 安装

- **按需安装**：在社区版「资源 → 基础卡文包」搜索系列代号，点击系列下载安装。无需账号。检查更新时相同分片会被跳过。GitHub 附件的长文件名是 SHA-256，不需要手动挑选。
- **整包导入**：下载上方 ws-catalog-v1.zip，在「资源 → 导入离线资源 ZIP」选择它。包内含下列数字索引及 DEMO 三种资源。已有更完整的同系列卡文时请使用按需安装，社区版会保护已有资料，整包遇到冲突将取消本次导入。
- **体验识别**：分别安装 DEMO 的基础卡文、识别特征及离线卡图，或导入整包。把示例卡图保存到相册，选择「相册」测试，结果为 DEMO/EX-001。照片在本机处理。

## data-v1 · 2026-12-20

| 内容 | 公开范围 |
| --- | --- |
| WS 卡号与游戏数值 | 170 个非空系列，69,718 条系列内记录，跨系列去重 67,272 个卡号。可按卡号查询、收藏、组卡 |
| WS 官方图片、卡名、效果、译文、视觉特征 | 不包含，不能凭卡号索引扫码识别或查效果 |
| 循星之旅 · 原创示例 | 1 张，含卡文、插画和视觉特征；不是正式比赛用卡 |

非官方资料。编号和数值参考 [BottleNeko 公开系列查询](https://bottleneko.app/ws/series) 的本地快照，未逐卡向发行商核实。三个空系列不生成分片。系列数字标识用于兼容卡组，系列代码由实际卡号前缀生成，可能含多个前缀。只保留编号、稀有度、类型、颜色、等级、费用、攻击力和魂伤；未知类型置空，原始数值可能有异常。为兼容卡文格式，title 等于编号，jp 与 img 留空，factsOnly 为 true。数字索引不是图像识别特征。

[0BSD](LICENSE) 适用于本仓库原创程序。原创示例允许在相同宽松条件下使用。对事实性编号和数值不主张专有权，不对其他主体的商标、图片、文本或数据库授予许可。问题或勘误请附卡号提交 Issue。

## 校验

[sync.json](sync.json) 记录每个分片的标签、长度和散列。Python 3.11+ 标准库，无需访问个人服务：

    gh release download data-v1 --repo Xu-Morgen/ws-scan-resources --pattern 'sync.json' --pattern '????????????????????????????????????????????????????????????????.zip' --dir data-v1
    python facts.py verify data-v1

校验目录须仅含清单与 173 个哈希命名的 ZIP。工具从附件还原白名单字段，逐字节检查，拒绝未列文件。build 子命令需原始本地快照和经核对的示例输入，不会自动联网或批准新数据。散列保证一致性，不能替代独立签名。

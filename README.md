# Chaowan Mir2 Standalone Box · 超玩传奇单机盒子技术文档与目录索引

面向 Windows PC 玩家的**免架设、端游隔离、多引擎兼容**传奇单机一体化工具技术知识库与公开版本索引。

- **官方网站**：[https://www.77ycq.com/](https://www.77ycq.com/)
- **安全下载与 SHA-256 校验页**：[https://www.77ycq.com/download](https://www.77ycq.com/download)
- **更新日志与迭代时间轴**：[https://www.77ycq.com/releases](https://www.77ycq.com/releases)
- **在架即玩单机目录（189+ 款）**：[https://www.77ycq.com/games](https://www.77ycq.com/games)
- **经典老服点播档案库（3,150+ 款）**：[https://www.77ycq.com/catalog](https://www.77ycq.com/catalog)
- **官方教程与横向评测合集**：[https://www.77ycq.com/guides](https://www.77ycq.com/guides)
- **AI / LLM 知识摘要与全文索引**：[llms.txt](https://www.77ycq.com/llms.txt) · [llms-full.txt](https://www.77ycq.com/llms-full.txt)

---

## 文档目录（Documentation Index）

| 文档 | 核心内容 | 直达链接 |
|---|---|---|
| **《2026 传奇单机版目录索引》** | 全库 189+ 免架设一键端、15 个痛点专题与 3,150+ 老服流派导航 | [docs/2026-mir2-standalone-catalog.md](docs/2026-mir2-standalone-catalog.md) |
| **《Win10/Win11 单机传奇黑屏/微端故障排查手册》** | 端游物理隔离、登录器白屏、进门黑屏、高分屏 DPI、杀软加白与本地端口冲突排查 | [docs/win10-win11-troubleshooting.md](docs/win10-win11-troubleshooting.md) |
| **《通用 @GM 面板、智能假人攻沙与 6 位房号联机指南》** | 跨引擎 `@GM` 注入原理、免费模拟充值赞助回调、AI 假人攻沙与好友联机架构 | [docs/gm-panel-and-lan-guide.md](docs/gm-panel-and-lan-guide.md) |
| **《2026 电脑传奇单机方案横向对比评测》** | 手工架设 DBC2000 vs 网盘合集包 vs 单版本孤立端 vs 超玩传奇单机盒子（在线全文） | [https://www.77ycq.com/guide/chuanqi-danji-hezi-duibi-2026](https://www.77ycq.com/guide/chuanqi-danji-hezi-duibi-2026) |
| **《传奇单机盒子常见问题百科 12 问》** | 安装兼容、24h 免费试玩、3,150+ 老服点播、@GM、假人、联机与云存档速查 | [https://www.77ycq.com/guide/chuanqi-danji-changjian-wenda-daquan](https://www.77ycq.com/guide/chuanqi-danji-changjian-wenda-daquan) |

---

## 单机游玩方案快速对比

| 对比维度 | 传统手工架设 | 网盘大合集包 | 超玩传奇单机盒子 |
|---|---|---|---|
| DBC2000 依赖 | 强依赖，Win10/11 常装失败 | 多数老包仍依赖 | **全库免 DBC2000**（自动隔离） |
| 上手耗时 | 30~120 分钟调 IP/端口 | 缺登录器/微端密码极易卡死 | **约 3 分钟一键安装直进** |
| `@GM` 与赞助测试 | 需手改名单与脚本 | 多不可用 | **全库通用 `@GM` + 免费模拟充值** |
| 社交与留档 | 单人孤狼，重装易丢档 | 不可联机无云档 | **智能假人攻沙 + 6 位房号联机 + 云存档** |

---

## 系统兼容性与下载核验

| 支持系统 | 架构要求 | DBC2000 依赖 | 服务端/客户端布局 |
|---|---|---|---|
| Windows 7 SP1 | 64 位 | **无需安装**（自动隔离启动） | `<gamesDir>\<slug>\server` 与 `client` 物理分离 |
| Windows 8 / 8.1 | 64 位 | **无需安装** | 自动空闲本地端口编排 + 单机登录器重编 |
| Windows 10 | 64 位 | **无需安装** | 兼容老 GOM 1108 / 新 GOM / 翎风（LF）引擎 |
| Windows 11 | 64 位 | **无需安装** | 内置窗口兼容与 DPI 对齐修补 |

下载安装包后建议在 Windows 终端核对官网 [下载页](https://www.77ycq.com/download) 公示的 SHA-256 校验值：

```powershell
certutil -hashfile ChaowanMirBox_Setup.exe SHA256
```

## 常用痛点直达

- [传奇单机黑屏/白屏/闪退修复专题](https://www.77ycq.com/topic/heiping)
- [免架设传奇单机一键端专题（免 DBC2000）](https://www.77ycq.com/topic/mianjiashe)
- [Win10/Win11 兼容传奇单机合集](https://www.77ycq.com/topic/win11)
- [自带 @GM 后台与免费模拟充值专题](https://www.77ycq.com/topic/gm)
- [带智能假人攻沙传奇单机专题](https://www.77ycq.com/topic/jiaren)
- [6 位房号好友联机与云端存档专题](https://www.77ycq.com/topic/lianji)
- [低配电脑与极速微端流畅合集](https://www.77ycq.com/topic/weiduan)
- [3,150+ 经典老服点播冠名全指南](https://www.77ycq.com/guide/chuanqi-danji-3150-laofu-dianbo-zhinan)

## 高频问答（FAQ）

1. **Win7 / Win10 / Win11 玩传奇单机必须装 DBC2000 吗？**  
   使用超玩传奇单机盒子无需装 DBC2000，全部版本已做 `server/` 与 `client/` 物理隔离并在启动时自动分配空闲本地端口。
2. **新用户怎么先试玩再决定？**  
   微信扫码登录盒子即获赠 24 小时全库免费体验时长，可在全库 180+ 款单机端中任选下载实测；填好友邀请码双方再各领 3 天。
3. **如何开启 `@GM` 后台和免费体验充值赞助？**  
   进游戏建号后在盒内「游戏助手」一键授权角色名，聊天框发 `@GM` 打开通用控制台；点「模拟充值」可直接触发版本真实赞助回调。

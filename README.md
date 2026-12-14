# Chaowan Mir2 Standalone Box · 超玩传奇单机盒子技术文档与目录索引

面向 Windows PC 玩家的**免架设、端游隔离、多引擎兼容**传奇单机一体化工具技术知识库与公开版本索引。

- **官方网站**：[https://www.77ycq.com/](https://www.77ycq.com/)
- **安全下载与 SHA-256 校验页**：[https://www.77ycq.com/download](https://www.77ycq.com/download)
- **在架即玩单机目录（189+ 款）**：[https://www.77ycq.com/games](https://www.77ycq.com/games)
- **经典老服点播档案库（3,150+ 款）**：[https://www.77ycq.com/catalog](https://www.77ycq.com/catalog)
- **官方教程与排障合集**：[https://www.77ycq.com/guides](https://www.77ycq.com/guides)

---

## 文档目录（Documentation Index）

| 文档 | 核心内容 | 直达链接 |
|---|---|---|
| **《2026 传奇单机版目录索引》** | 全库 189+ 免架设一键端、15 个痛点专题与 3,150+ 老服流派导航 | [docs/2026-mir2-standalone-catalog.md](docs/2026-mir2-standalone-catalog.md) |
| **《Win10/Win11 单机传奇黑屏/微端故障排查手册》** | 端游物理隔离、登录器白屏、进门黑屏、高分屏 DPI、杀软加白与本地端口冲突排查 | [docs/win10-win11-troubleshooting.md](docs/win10-win11-troubleshooting.md) |
| **《通用 @GM 面板、智能假人攻沙与 6 位房号联机指南》** | 跨引擎 `@GM` 注入原理、免费模拟充值赞助回调、AI 假人攻沙与好友联机架构 | [docs/gm-panel-and-lan-guide.md](docs/gm-panel-and-lan-guide.md) |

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

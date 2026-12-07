# 王永琦 · UI/UX 作品集

纯 HTML/CSS/JavaScript 静态网站，无需安装 npm 依赖。图片在本地资源目录或内嵌于案例页，不依赖外部字体/CDN。

## 本地预览

在此目录执行 `python3 -m http.server 8765`，打开 http://localhost:8765/ 。

## 页面与更新

- `index.html`：作品集首页、作品入口。
- `websites.html`：全部企业官网。
- `nplus.html`：N Plus Design 完整案例。
- `zhizhou.html`：芝舟租房完整案例。
- `yishe.html`：亿舍记 28 页高清案例。
- `smart-home.html`：智能家居完整案例。
- `furniture.html`：家居电商 13 张设计图。
- `housekeeping.html`：家政服务 90 张设计图（含设计变体）。
- `case-gallery.css`：阵列主视觉、倾斜铺排、完整页面网格。

替换现有案例：将新 HTML 替换对应文件，保留返回入口。新增案例：添加独立 HTML 和资源，再在首页添加项目链接。网格案例的 JSON 是素材清单；修改 JSON 不会自动重建 HTML，需要同时更新页面。

更新后运行 `sh scripts/update.sh "更新作品说明"`：检查资源、生成发布目录、提交并推送 GitHub。首次使用需运行 `gh auth login` 登录本人 GitHub 账号。不要把密码、token、原始个人文档放入本目录。

## 发布

运行 `python3 scripts/build.py`，生成 `dist/`。构建仅复制页面引用的素材，不发布旧版草稿与原始 PDF。

GitHub 仓库： https://github.com/wyongqi1017-cpu/yongqi-portfolio

GitHub Pages：在仓库 Settings → Pages 中选择 GitHub Actions。每次推送 main 后，`.github/workflows/pages.yml` 自动构建发布。须首次启用 Pages，工作流才能发布。

Cloudflare Pages 可导入同一 GitHub 仓库，构建命令 `python3 scripts/build.py`，输出目录 `dist`。之后推送代码可自动更新。自定义域名需要单独配置。

大陆访问：GitHub 代码托管与网站托管是两件事。本代码可部署于香港或大陆静态托管，不保证 github.io / pages.dev 在大陆各网络稳定。上线时需配置实际托管账号与域名，并用大陆网络实测；大陆节点的域名备案要求按服务商规则办理。

## 验证

已检查所有页面本地引用；桌面页面无 JavaScript 异常；新增案例手机宽度390px无横向溢出。项目页面展示的是设计稿，不是可交易/预约的真实业务应用。

## 2026-12-08 新增作品

华裕差旅81张、环态回收5张、垃圾分类33张、医疗助手41张、知识星球18张、社群64张、本地生活54张，共296张（包含设计状态与变体）。各项目独立HTML，JSON记录素材名称，assets下同名目录保存原图。全部页面网格支持新标签页放大原图。
向限建筑与N PLUS卡片链接公开官网；N PLUS设计案例保留单独入口。不使用管理后台作为访客入口。

首页仅保留芝舟租房、亿舍记、家居电商、家政服务、智能家居5个精选项目；目录的“移动端产品设计”跳转apps.html，汇总全部12个项目。新增7个案例的返回入口指向apps.html。

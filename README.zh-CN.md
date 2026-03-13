# Long-Running Agent Harness

<p align="right">
  <a href="./README.md">English</a> | <strong>中文</strong>
</p>

> 🚀 让 AI Agent 在多个会话间持续高效工作，告别上下文丢失的困扰
> 融合 Anthropic 双 Agent 模式与 OpenAI Harness Engineering 最佳实践

<p align="center">
  <a href="#-快速开始">快速开始</a> •
  <a href="#-核心概念">核心概念</a> •
  <a href="#-项目结构">项目结构</a> •
  <a href="#-使用指南">使用指南</a> •
  <a href="#-最佳实践">最佳实践</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Agent-AI%20Powered-blue?style=flat-square" alt="AI Powered">
  <img src="https://img.shields.io/badge/Anthropic-Research-green?style=flat-square" alt="Anthropic Research">
  <img src="https://img.shields.io/badge/OpenAI-Engineering-purple?style=flat-square" alt="OpenAI Engineering">
  <img src="https://img.shields.io/badge/Context-Window%20Management-orange?style=flat-square" alt="Context Management">
</p>

---

## 📖 简介

**Long-Running Agent Harness** 是一个融合两大 AI 实验室研究成果的生产级框架：

- **[Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)** 的**双 Agent 架构**（Two-Agent Pattern）
- **[OpenAI](https://openai.com/index/harness-engineering/)** 的**Harness Engineering** 原则（Agent Legibility、Progressive Disclosure、Architectural Constraints）

专门解决 AI Agent 在**跨多个上下文窗口**工作时面临的挑战，让 Agent 能够像专业软件工程师一样进行**长期、可持续**的项目开发。

### 为什么需要这个框架？

想象一个软件项目，工程师们轮流工作，但每个新来的工程师都对之前的工作一无所知。这就是 AI Agent 面临的现实：**每次会话都是全新的上下文**。

本框架通过**双 Agent 架构**和**结构化工件**，让 Agent 能够：

- ✅ **持续迭代** - 跨会话保持工作状态
- ✅ **增量开发** - 每次只专注一个功能
- ✅ **质量保证** - 每个功能都经过端到端测试
- ✅ **状态透明** - 随时了解项目进展

---

## ✨ 特性

| 特性 | 描述 | 来源 |
|------|------|------|
| 🎯 **双 Agent 架构** | Initializer Agent 初始化 + Coding Agent 迭代开发 | Anthropic |
| 📋 **结构化功能清单** | JSON 格式的功能列表，所有功能初始标记为待完成 | Anthropic |
| 📝 **会话历史追踪** | Markdown 格式的进度日志，人可读、Agent 可理解 | Anthropic |
| 📖 **渐进式披露** | AGENTS.md 入口 + docs/ 分层文档，按需加载 | OpenAI |
| 🏗️ **五层架构** | Types → Repositories → Runtime → Services → UI | OpenAI |
| 🔒 **架构硬约束** | 自定义 Linter 强制分层依赖规则 | OpenAI |
| 👁️ **Agent 可读性** | 代码组织优化为 Agent 理解，而非人类审美 | OpenAI |
| 🚀 **一键环境启动** | `init.sh` 脚本自动配置开发环境 | Anthropic |
| ✅ **自动验证** | 内置验证工具确保项目结构正确 | Anthropic |
| 🔧 **多项目类型支持** | Web、API、Mobile、CLI 项目模板 | Anthropic |

---

## 🚀 快速开始

### 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/long-running-agent-harness.git
cd long-running-agent-harness

# 或者直接下载脚本使用
curl -O https://raw.githubusercontent.com/yourusername/long-running-agent-harness/main/skills/long-running-agent-harness/scripts/init_project.py
```

### 初始化新项目

```bash
# 初始化 Web 项目
python3 skills/long-running-agent-harness/scripts/init_project.py "My Web App" --type web --path ./my-app

# 初始化 API 项目
python3 skills/long-running-agent-harness/scripts/init_project.py "My API" --type api --path ./my-api

# 进入项目
cd ./my-app
```

### 项目结构

初始化后的项目包含以下文件：

```
my-app/
├── AGENTS.md               # 📖 Agent 入口点（<100行）
├── docs/
│   ├── executive-plans/    # 📋 执行计划
│   │   ├── roadmap.md      # 产品路线图
│   │   └── current-sprint.md # 当前迭代
│   ├── design-docs/        # 🏗️ 设计文档
│   │   ├── architecture.md # 架构设计
│   │   └── data-model.md   # 数据模型
│   └── references/         # 📚 参考资料
│       ├── conventions.md  # 代码规范
│       └── troubleshooting.md # 故障排除
├── features.json           # 📋 功能需求清单（核心文件）
├── claude-progress.txt     # 📝 会话进度日志
├── init.sh                # 🚀 环境启动脚本
├── README.md              # 📖 项目说明
├── .gitignore             # 🚫 Git 忽略配置
├── scripts/lint/          # 🔒 架构约束检查
│   ├── layer-check.py     # 分层依赖检查
│   ├── naming-check.py    # 命名规范检查
│   └── structure-check.py # 目录结构检查
└── src/                   # 💻 源码（五层架构）
    ├── types/             # 类型定义
    ├── repositories/      # 数据访问
    ├── runtime/           # 运行时/配置
    ├── services/          # 业务逻辑
    └── ui/                # UI 组件
```

### 验证项目

```bash
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./my-app
```

---

## 🧠 核心概念

### 问题：长时运行 Agent 的挑战

Agent 在**离散会话**中工作，每个新会话都没有之前工作的记忆：

```
会话 1          会话 2          会话 3
  │              │              │
  ▼              ▼              ▼
工作 A ──??──→ 工作 B ──??──→ 工作 C
  │              │              │
上下文丢失      上下文丢失      上下文丢失
```

### 解决方案：双 Agent 架构

通过**结构化工件**在会话间传递状态：

```
┌─────────────────────────────────────────────────────────────┐
│                    第一次会话                                │
│  ┌──────────────┐                                          │
│  │ Initializer  │ 创建：                                    │
│  │ Agent        │  - features.json（所有功能标记为 failing） │
│  │              │  - claude-progress.txt（进度日志模板）      │
│  │              │  - init.sh（环境启动脚本）                  │
│  │              │  - Git 仓库 + 初始提交                      │
│  └──────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    第 N 次会话                               │
│  ┌──────────────┐                                          │
│  │ Coding       │ 工作流：                                   │
│  │ Agent        │  1. 读取 claude-progress.txt              │
│  │              │  2. 读取 features.json                     │
│  │              │  3. 运行 ./init.sh 启动环境                 │
│  │              │  4. 选择最高优先级功能                      │
│  │              │  5. 实现功能 + 端到端测试                   │
│  │              │  6. 提交代码 + 更新进度日志                  │
│  └──────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
```

### 关键工件

| 文件 | 作用 | 格式 |
|------|------|------|
| `features.json` | 功能需求的真实来源，所有功能初始为 `passes: false` | JSON |
| `claude-progress.txt` | 会话历史记录，帮助 Agent 快速理解状态 | Markdown |
| `init.sh` | 一键启动开发环境，确保环境一致性 | Shell |
| Git 历史 | 代码变更记录，带描述性提交信息 | Git |

---

## 📝 使用指南

### 1. Initializer Agent 提示词

第一次会话使用的提示词：

```
你是 Initializer Agent。你的任务是为长时运行项目初始化环境。

任务：为 "{PROJECT_DESCRIPTION}" 初始化环境

必需输出：

1. **init.sh**：能够：
   - 安装依赖
   - 设置环境变量
   - 启动开发服务器
   - 验证服务器运行状态

2. **features.json**：完整的 JSON 文件，包含：
   - 至少 10 个功能点
   - 每个功能包含：id、category、priority、description、steps[]、passes (false)
   - 所有功能初始标记为 failing

3. **claude-progress.txt**：初始进度日志，包含：
   - 项目描述
   - 环境详情
   - 会话模板

4. **初始 Git 提交**：提交所有文件，消息为 "Initial setup: {description}"

约束：
- 不要实现任何功能，只搭建脚手架
- 确保下一个 Agent 能理解需要构建什么
- 测试 init.sh 确实能工作后再结束
```

### 2. Coding Agent 提示词

后续会话使用的提示词：

```
你是 Coding Agent。你的任务是每次实现一个功能。

会话启动（必须先做）：
1. 运行 `pwd` 确认工作目录
2. 读取 `claude-progress.txt` 了解当前状态
3. 读取 `features.json` 查看功能列表
4. 运行 `git log --oneline -10` 查看近期工作
5. 运行 `./init.sh` 启动环境
6. 执行基本冒烟测试（如：加载首页）

你的任务：
- 从 features.json 选择一个 failing 功能（按优先级）
- 完整实现该功能
- 端到端测试
- 在 features.json 中标记为 passing
- 提交描述性提交信息
- 更新 claude-progress.txt

规则：
- 一次只做一个功能
- 代码保持 "可合并到主分支" 状态
- 用 Git 回滚损坏的更改
- 像人类用户一样测试（Web 应用使用浏览器自动化）
- 未完全验证前不要标记为 passing
- 如果卡住，记录问题并提交已有成果

会话结束：
1. 确保所有测试通过
2. 提交更改：`git commit -m "feat-[ID]: [description]"`
3. 更新 claude-progress.txt 会话摘要
4. 记录下一个要处理的功能
```

### 3. Feature 清单结构

```json
{
  "version": "1.0.0",
  "project": "My Project",
  "features": [
    {
      "id": "feat-001",
      "category": "ui",
      "priority": "high",
      "description": "清晰、可执行的功能描述",
      "steps": [
        "步骤 1: 执行某个操作",
        "步骤 2: 验证预期结果",
        "步骤 3: 检查边界情况"
      ],
      "passes": false,
      "notes": ""
    }
  ],
  "completed_count": 0,
  "total_count": 1
}
```

**关键规则**：
- 所有功能初始 `passes: false`
- Coding Agent 只能修改 `passes` 字段和添加 notes
- **绝不允许**删除或编辑测试步骤
- 使用 JSON 而非 Markdown（Agent 不太可能误改）
- 每个功能包含详细、可验证的步骤

---

## 🎯 常见失败模式与解决

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| **One-shotting** | Agent 试图一次性实现所有功能 | 强制一次一个功能 |
| **提前庆祝** | 功能未测试就标记完成 | 要求端到端验证 |
| **无文档 Bug** | Agent 留下损坏的状态 | 先运行冒烟测试 |
| **丢失上下文** | Agent 忘记之前的工作 | 每次会话读取 AGENTS.md |
| **上下文溢出** | 会话运行时间过长 | 2 小时后停止，开启新会话 |
| **架构漂移** | Agent 绕过分层架构 | Linter 强制执行 |
| **文档膨胀** | AGENTS.md 内容过多 | 渐进式披露，详细内容放 docs/ |

---

## 📚 最佳实践

### ✅ 应该做的

- 使用 JSON 存储功能清单（而非 Markdown）
- 一次只做一个功能
- 标记完成前进行端到端测试
- 提交包含描述性信息的提交
- 每次会话更新 AGENTS.md 和进度日志
- 先运行冒烟测试
- **遵循渐进式披露**（AGENTS.md → docs/）
- **运行 Linter 检查**（`npm run lint`）
- **遵循五层架构**（Types → UI）
- **编写 Agent 可读代码**（显式、可预测）

### ❌ 不应该做的

- 让 Agent 一次性处理多个功能
- 未经测试就允许标记完成
- 跳过文档
- 留下损坏的环境
- 同时处理多个功能
- **把详细内容放在 AGENTS.md**（使用 docs/）
- **绕过架构分层**（会被 Linter 阻止）
- **为美观牺牲可读性**（Agent 优先）

---

## 🔧 工具脚本

### `init_project.py` - 初始化新项目

```bash
python3 skills/long-running-agent-harness/scripts/init_project.py "项目名称" --type web --path ./项目路径
```

**参数**：
- `--type`: 项目类型（web, api, mobile, cli）
- `--path`: 项目路径
- `--no-git`: 跳过 Git 初始化

### `validate_project.py` - 验证项目

```bash
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./项目路径
```

验证内容：
- 必需文件是否存在（AGENTS.md、features.json 等）
- docs/ 文档结构是否完整
- src/ 五层架构目录是否正确
- features.json 结构是否正确
- init.sh 是否可执行
- linter 脚本是否配置
- Git 仓库是否设置

### `generate_features.py` - 生成功能清单

```bash
python3 skills/long-running-agent-harness/scripts/generate_features.py "项目名称" --type web -o features.json
```

---

## 📂 完整示例

```bash
# 1. 初始化项目
python3 skills/long-running-agent-harness/scripts/init_project.py "My App" --type web --path ./my-app
cd ./my-app

# 2. 查看生成的文件
cat features.json
cat claude-progress.txt

# 3. 第一次会话：Initializer Agent
# Agent 读取提示词，设置环境，提交初始文件

# 4. 第 N 次会话：Coding Agent
# Agent 读取进度日志
# Agent 运行 init.sh
# Agent 选择一个功能
# Agent 实现、测试、提交
# Agent 更新进度日志

# 5. 验证项目状态
python3 skills/long-running-agent-harness/scripts/validate_project.py --path ./my-app
```

---

## 🤝 贡献

欢迎贡献！请查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何参与。

### 开发流程

```bash
# 克隆仓库
git clone https://github.com/yourusername/long-running-agent-harness.git

# 创建功能分支
git checkout -b feature/amazing-feature

# 提交更改
git commit -m "feat: add amazing feature"

# 推送分支
git push origin feature/amazing-feature

# 创建 Pull Request
```

---

## 📄 许可证

[MIT](LICENSE) © 2026

---

## 🙏 致谢

本框架融合两大 AI 实验室的研究成果：

### Anthropic
- 原文：[Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- 贡献：双 Agent 架构、结构化工件、会话连续性
- 作者：Justin Young 及 Anthropic 工程团队

### OpenAI
- 原文：[Harness Engineering](https://openai.com/index/harness-engineering/)
- 贡献：Agent Legibility、Progressive Disclosure、Architectural Hard Constraints
- 作者：OpenAI Applied Engineering 团队

特别感谢 Claude Agent SDK 团队为长时运行 Agent 提供的工具和灵感。

---

## 📞 支持与反馈

- 🐛 [提交 Bug](https://github.com/yourusername/long-running-agent-harness/issues)
- 💡 [功能建议](https://github.com/yourusername/long-running-agent-harness/discussions)
- 📧 联系：your-email@example.com

---

<p align="center">
  <b>让 AI Agent 像专业工程师一样工作</b><br>
  持久、可靠、可预测
</p>

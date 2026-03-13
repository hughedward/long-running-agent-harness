# Progressive Disclosure（渐进式披露）

> OpenAI Harness Engineering 核心概念：分层文档结构，让 Agent 按需加载

---

## 核心概念

渐进式披露是文档组织的核心策略：从 100 行的目录（AGENTS.md）开始，按需深入到具体文档。

```
AGENTS.md (100行目录)
    │
    ├── docs/executive-plans/ (执行计划)
    │   ├── roadmap.md
    │   └── current-sprint.md
    │
    ├── docs/design-docs/ (设计文档)
    │   ├── architecture.md
    │   ├── data-model.md
    │   └── api-design.md
    │
    └── docs/references/ (参考资料)
        ├── conventions.md
        ├── troubleshooting.md
        └── decisions/
            ├── adr-001.md
            └── adr-002.md
```

---

## 文件结构详解

### 1. AGENTS.md - 项目入口

**位置**: 项目根目录
**长度**: 不超过 100 行
**目的**: Agent 的第一站，提供导航和上下文

```markdown
# {PROJECT_NAME} - Agent 指南

## 快速开始

```bash
# 1. 启动环境
./init.sh

# 2. 查看当前任务
cat features.json | jq '.features[] | select(.passes == false)'

# 3. 查看进度
cat claude-progress.txt
```

## 项目概述

- **类型**: {web|api|mobile|cli}
- **技术栈**: {React/Node/TypeScript/etc}
- **当前阶段**: {planning/development/testing}
- **最后更新**: {YYYY-MM-DD}

## 文档导航

| 文档 | 用途 | 何时阅读 |
|------|------|----------|
| [docs/executive-plans/roadmap.md](docs/executive-plans/roadmap.md) | 项目路线图 | 第一次会话 |
| [docs/executive-plans/current-sprint.md](docs/executive-plans/current-sprint.md) | 当前迭代 | 每次会话 |
| [docs/design-docs/architecture.md](docs/design-docs/architecture.md) | 架构设计 | 实现功能前 |
| [docs/references/conventions.md](docs/references/conventions.md) | 代码规范 | 编写代码前 |
| [docs/references/troubleshooting.md](docs/references/troubleshooting.md) | 问题排查 | 遇到问题时 |

## 关键文件

| 文件 | 作用 |
|------|------|
| `features.json` | 功能清单（真实来源） |
| `claude-progress.txt` | 会话历史 |
| `init.sh` | 环境启动 |

## 当前状态

- **功能进度**: {X}/{Y} ({Z}%)
- **当前冲刺**: Sprint {N}
- **优先级**: {描述当前重点}
- **已知问题**: {关键问题}

## Agent 提示词

### 初始化 Agent
```
{Initializer Agent 提示词}
```

### 编码 Agent
```
{Coding Agent 提示词}
```
```

---

### 2. docs/executive-plans/ - 执行计划

**内容**: 高层次计划和路线图

#### roadmap.md
```markdown
# 产品路线图

## 阶段 1: MVP (Month 1-2)
- [x] 用户注册/登录
- [x] 基础 CRUD
- [ ] 支付集成

## 阶段 2: 功能扩展 (Month 3-4)
- [ ] 高级搜索
- [ ] 批量操作
- [ ] 报表导出

## 阶段 3: 优化 (Month 5-6)
- [ ] 性能优化
- [ ] 移动端适配
- [ ] 国际化
```

#### current-sprint.md
```markdown
# Sprint 5 (2025-01-15 ~ 2025-01-29)

## 目标
完成支付模块核心功能

## 计划功能
| ID | 功能 | 负责人 | 状态 |
|----|------|--------|------|
| feat-042 | 支付网关集成 | - | 🟡 进行中 |
| feat-043 | 支付记录 | - | ⚪ 未开始 |
| feat-044 | 退款流程 | - | ⚪ 未开始 |

## 阻塞问题
- feat-042: 等待 Stripe 账户审核

## 回顾
- Sprint 4 完成度: 90%
- 遗留问题: feat-038 性能优化延期
```

---

### 3. docs/design-docs/ - 设计文档

**内容**: 详细技术设计

#### architecture.md
```markdown
# 架构设计

## 系统架构图
```
[Client] → [API Gateway] → [Services] → [Database]
```

## 分层架构

### 1. UI Layer
- 职责: 用户界面渲染
- 位置: `src/ui/`
- 规则: 不直接调用 API，通过 Services

### 2. Service Layer
- 职责: 业务逻辑
- 位置: `src/services/`
- 规则: 不直接访问数据库，通过 Repositories

### 3. Repository Layer
- 职责: 数据访问
- 位置: `src/repositories/`
- 规则: 只处理数据存取，无业务逻辑

## 数据流
```
UI → Service → Repository → Database
  ↑
  └──── Response ────────────────┘
```

## 关键决策
- 使用 Repository 模式隔离数据访问
- 使用依赖注入管理依赖
- 使用事件驱动处理异步操作
```

#### data-model.md
```markdown
# 数据模型

## 实体关系

```
User ||--o{ Order : places
Order ||--|{ OrderItem : contains
Product ||--o{ OrderItem : included
```

## 核心实体

### User
```typescript
interface User {
  id: string;           // UUID
  email: string;        // 唯一
  name: string;
  role: 'user' | 'admin';
  createdAt: Date;
  updatedAt: Date;
}
```

### Order
```typescript
interface Order {
  id: string;
  userId: string;       // FK: User.id
  status: OrderStatus;
  total: number;        // 分，避免浮点
  items: OrderItem[];
  createdAt: Date;
}
```

## 索引策略
- User.email: 唯一索引
- Order.userId: 普通索引
- Order.createdAt: 用于查询优化
```

#### api-design.md
```markdown
# API 设计

## 基础信息
- Base URL: `/api/v1`
- 认证: Bearer Token
- Content-Type: `application/json`

## 端点列表

### Users
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/users` | 创建用户 | No |
| GET | `/users/:id` | 获取用户 | Yes |
| PUT | `/users/:id` | 更新用户 | Yes |
| DELETE | `/users/:id` | 删除用户 | Yes |

### Orders
| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/orders` | 创建订单 | Yes |
| GET | `/orders` | 列表查询 | Yes |
| GET | `/orders/:id` | 获取详情 | Yes |

## 错误格式
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input",
    "details": [
      { "field": "email", "message": "Required" }
    ]
  }
}
```
```

---

### 4. docs/references/ - 参考资料

**内容**: 代码规范、故障排除、决策记录

#### conventions.md
```markdown
# 代码规范

## 命名规范

### 文件
- 小写，kebab-case: `user-service.ts`
- 测试文件后缀: `user-service.test.ts`
- 类型文件后缀: `user-types.ts`

### 变量
- camelCase: `userName`, `orderCount`
- 常量: UPPER_SNAKE_CASE: `API_URL`
- 布尔值前缀: `is`, `has`, `should`: `isActive`

### 类/接口
- PascalCase: `UserService`, `OrderRepository`
- 接口不标记: `User` (不是 `IUser`)
- 实现类具体: `PrismaUserRepository`

## 导入排序
```typescript
// 1. 外部依赖
import React from 'react';
import express from 'express';

// 2. 内部绝对导入
import { User } from '~/types';
import { config } from '~/config';

// 3. 内部相对导入
import { formatUser } from './utils';
```

## 错误处理
- 使用自定义错误类
- 在边界处捕获和转换
- 不吞没错误
```

#### troubleshooting.md
```markdown
# 故障排除

## 常见问题

### 环境无法启动
**症状**: `./init.sh` 失败
**原因**: Node 版本不匹配
**解决**: `nvm use` 切换到正确版本

### 数据库连接失败
**症状**: `ECONNREFUSED`
**原因**: PostgreSQL 未运行
**解决**: `brew services start postgresql`

### 测试失败
**症状**: E2E 测试超时
**原因**: 开发服务器未启动
**解决**: 确保 `./init.sh` 成功完成

## 调试技巧

### 查看日志
tail -f logs/app.log

### 数据库查询
npm run db:query "SELECT * FROM users LIMIT 10"

### API 测试
curl http://localhost:3000/api/health
```

---

### 5. docs/references/decisions/ - 架构决策记录

#### adr-001-use-json-for-features.md
```markdown
# ADR-001: 使用 JSON 存储功能清单

## 状态
✅ 已接受

## 背景
需要选择功能清单的存储格式。

## 决策
使用 JSON 而非 Markdown。

## 原因
- JSON 结构化，Agent 不会误改
- 支持程序验证
- 与代码更好集成

## 后果
- 正面: 可靠性提高
- 负面: 人类阅读稍差
```

---

## 渐进式披露工作流程

### 第一次会话（Initializer Agent）

```
1. 阅读 AGENTS.md（获取概览）
   │
2. 阅读 docs/executive-plans/roadmap.md（了解方向）
   │
3. 创建 docs/design-docs/ 初始文档
   │
4. 设置项目结构
```

### 后续会话（Coding Agent）

```
1. 阅读 AGENTS.md（快速回顾）
   │
2. 阅读 docs/executive-plans/current-sprint.md（了解当前重点）
   │
3. 阅读相关设计文档（实现前）
   │
4. 阅读 docs/references/conventions.md（编码前）
   │
5. 实现功能
```

### 遇到问题时

```
1. 阅读 AGENTS.md（确认上下文）
   │
2. 阅读 docs/references/troubleshooting.md（查找解决方案）
   │
3. 阅读 docs/references/decisions/（了解历史决策）
   │
4. 解决问题
```

---

## 文档维护规则

### AGENTS.md
- **谁更新**: Initializer Agent 创建，每次会话后更新
- **更新内容**: 当前状态、进度、已知问题
- **长度限制**: 严格保持 < 100 行

### 执行计划
- **roadmap.md**: Initializer Agent 创建，每 Sprint 回顾时更新
- **current-sprint.md**: Initializer Agent 创建，每次会话后更新

### 设计文档
- **谁更新**: 架构变更时更新
- **如何更新**: 创建 ADR，更新设计文档
- **不变性**: 已发布的设计不修改，添加新版本

### 参考资料
- **conventions.md**: 代码规范变更时更新
- **troubleshooting.md**: 遇到新问题并解决后添加
- **decisions/**: 重大决策时添加新的 ADR

---

## 关键原则

1. **分层加载**: 从不一次性加载所有文档
2. **按需深入**: 只在需要时阅读详细文档
3. **保持最新**: AGENTS.md 和 current-sprint.md 必须及时更新
4. **可追溯**: 所有决策都有 ADR，所有问题都有记录

---

> **核心洞察**：渐进式披露让 Agent 像人类一样工作——先看目录，再按需深入。避免一次性加载过多信息导致上下文溢出。

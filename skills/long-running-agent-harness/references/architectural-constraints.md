# Architectural Hard Constraints（架构硬约束）

> OpenAI Harness Engineering 核心概念：通过严格分层和自定义 linter 强制代码结构

---

## 核心理念

**不是建议，而是强制**。架构硬约束通过工具和验证确保 Agent 无法违反架构规则。

```
传统方式：
"请按分层架构编写代码" → Agent 可能忘记或误解

硬约束方式：
自定义 linter 强制：✅ 编译通过 / ❌ 编译失败
```

---

## 分层架构

### 五层架构

```
┌─────────────────────────────────────┐
│           UI Layer                  │  ← React 组件、Vue 模板、CLI 界面
│    (components, pages, views)       │
├─────────────────────────────────────┤
│         Service Layer               │  ← 业务逻辑、用例
│   (services, use-cases, workflows)  │
├─────────────────────────────────────┤
│         Runtime Layer               │  ← 启动、配置、依赖注入
│   (runtime, config, container)      │
├─────────────────────────────────────┤
│       Repository Layer              │  ← 数据访问抽象
│   (repositories, gateways)          │
├─────────────────────────────────────┤
│        Types Layer                  │  ← 共享类型定义
│       (types, interfaces)           │
└─────────────────────────────────────┘

规则：
- 上层可以依赖下层
- 下层不能依赖上层
- 同层之间不能依赖（避免循环）
```

---

## 依赖规则

### ✅ 允许的依赖

```typescript
// UI → Service (✅ 允许)
import { UserService } from '../services/user-service';

// Service → Repository (✅ 允许)
import { UserRepository } from '../repositories/user-repository';

// Repository → Types (✅ 允许)
import { User } from '../types/user';

// 任何层 → Types (✅ 允许)
import { Order } from '../types/order';
```

### ❌ 禁止的依赖

```typescript
// Repository → UI (❌ 禁止)
import { UserComponent } from '../ui/user-component';  // ERROR!

// Repository → Service (❌ 禁止)
import { UserService } from '../services/user-service';  // ERROR!

// Service → UI (❌ 禁止)
import { UserPage } from '../ui/user-page';  // ERROR!

// UI → Repository (❌ 禁止 - 必须通过 Service)
import { UserRepository } from '../repositories/user-repository';  // ERROR!
```

---

## 自定义 Linter 实现

### 1. 依赖检查脚本

```python
#!/usr/bin/env python3
# scripts/lint/layer-check.py

import os
import re
import sys
from pathlib import Path

LAYER_ORDER = ['types', 'repositories', 'runtime', 'services', 'ui']

# 定义哪些层可以依赖哪些层
ALLOWED_DEPS = {
    'types': [],           # 类型层不依赖任何层
    'repositories': ['types'],  # 仓库层只依赖类型
    'runtime': ['types', 'repositories'],  # 运行时可以依赖类型和仓库
    'services': ['types', 'repositories', 'runtime'],  # 服务层可以依赖下方三层
    'ui': ['types', 'services', 'runtime'],  # UI 层可以依赖服务层
}

def get_layer(filepath: str) -> str | None:
    """从文件路径推断所属层"""
    parts = Path(filepath).parts
    for layer in LAYER_ORDER:
        if layer in parts:
            return layer
    return None

def extract_imports(content: str) -> list[str]:
    """从 TypeScript 文件提取导入"""
    imports = []
    # 匹配 import ... from '...'
    pattern = r"import\s+.*?\s+from\s+['\"](.+?)['\"]"
    imports = re.findall(pattern, content)
    return imports

def check_import(source_file: str, import_path: str) -> tuple[bool, str]:
    """检查导入是否违反分层规则"""
    source_layer = get_layer(source_file)
    if not source_layer:
        return True, ""

    # 推断导入的层
    import_layer = None
    for layer in LAYER_ORDER:
        if layer in import_path:
            import_layer = layer
            break

    if not import_layer:
        # 可能是外部依赖或相对导入到同层
        return True, ""

    # 检查是否允许
    allowed = ALLOWED_DEPS.get(source_layer, [])
    if import_layer not in allowed:
        return False, f"{source_layer} cannot import from {import_layer}"

    return True, ""

def main():
    errors = []

    for root, _, files in os.walk('src'):
        for file in files:
            if file.endswith('.ts') or file.endswith('.tsx'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r') as f:
                    content = f.read()

                imports = extract_imports(content)
                for imp in imports:
                    valid, message = check_import(filepath, imp)
                    if not valid:
                        errors.append(f"{filepath}: {message} (import: {imp})")

    if errors:
        print("❌ Layer violations found:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("✅ No layer violations")
        sys.exit(0)

if __name__ == '__main__':
    main()
```

### 2. package.json 集成

```json
{
  "scripts": {
    "lint": "npm run lint:types && npm run lint:layer && npm run lint:eslint",
    "lint:layer": "python3 scripts/lint/layer-check.py",
    "pre-commit": "npm run lint"
  }
}
```

---

## 目录结构约定

### 强制目录结构

```
src/
├── types/                    # 必须存在
│   ├── index.ts             # 导出所有类型
│   ├── user.ts              # 用户相关类型
│   └── order.ts             # 订单相关类型
│
├── repositories/             # 必须存在
│   ├── index.ts             # 导出所有仓库
│   ├── user-repository.ts   # 用户仓库接口
│   ├── order-repository.ts  # 订单仓库接口
│   └── prisma/              # 具体实现
│       ├── prisma-user-repository.ts
│       └── prisma-order-repository.ts
│
├── runtime/                  # 必须存在
│   ├── config.ts            # 配置管理
│   ├── container.ts         # 依赖注入容器
│   └── database.ts          # 数据库连接
│
├── services/                 # 必须存在
│   ├── index.ts             # 导出所有服务
│   ├── user-service.ts      # 用户服务
│   └── order-service.ts     # 订单服务
│
└── ui/                       # 必须存在
    ├── components/          # 通用组件
    ├── pages/               # 页面组件
    └── hooks/               # UI hooks
```

### 文件命名约定

```python
# scripts/lint/naming-check.py

import os
import re
import sys

NAMING_RULES = {
    'types/': {
        'pattern': r'^[a-z-]+-types\.ts$',
        'example': 'user-types.ts',
        'description': '类型文件必须以 -types.ts 结尾'
    },
    'repositories/': {
        'pattern': r'^[a-z-]+-repository\.ts$',
        'example': 'user-repository.ts',
        'description': '仓库文件必须以 -repository.ts 结尾'
    },
    'services/': {
        'pattern': r'^[a-z-]+-service\.ts$',
        'example': 'user-service.ts',
        'description': '服务文件必须以 -service.ts 结尾'
    },
}

def check_naming(filepath: str) -> list[str]:
    """检查文件命名是否符合规范"""
    errors = []
    for dir_pattern, rule in NAMING_RULES.items():
        if dir_pattern in filepath:
            filename = os.path.basename(filepath)
            if not re.match(rule['pattern'], filename):
                errors.append(
                    f"{filepath}: {rule['description']} (e.g., {rule['example']})"
                )
    return errors

def main():
    errors = []
    for root, _, files in os.walk('src'):
        for file in files:
            if file.endswith('.ts'):
                filepath = os.path.join(root, file)
                errors.extend(check_naming(filepath))

    if errors:
        print("❌ Naming violations found:")
        for error in errors:
            print(f"  - {error}")
        sys.exit(1)
    else:
        print("✅ All files follow naming conventions")
        sys.exit(0)

if __name__ == '__main__':
    main()
```

---

## 架构验证检查清单

### CI/CD 集成

```yaml
# .github/workflows/architecture-check.yml
name: Architecture Check

on: [push, pull_request]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Check layer dependencies
        run: python3 scripts/lint/layer-check.py
      - name: Check file naming
        run: python3 scripts/lint/naming-check.py
      - name: Check directory structure
        run: python3 scripts/lint/structure-check.py
```

### 本地开发集成

```bash
#!/bin/bash
# .git/hooks/pre-commit

echo "Running architecture checks..."

# 检查分层
python3 scripts/lint/layer-check.py || exit 1

# 检查命名
python3 scripts/lint/naming-check.py || exit 1

# 检查结构
python3 scripts/lint/structure-check.py || exit 1

echo "✅ All architecture checks passed"
```

---

## Agent 工作流与架构

### Initializer Agent 职责

```
1. 创建目录结构
   - src/types/
   - src/repositories/
   - src/runtime/
   - src/services/
   - src/ui/

2. 创建 linter 脚本
   - scripts/lint/layer-check.py
   - scripts/lint/naming-check.py
   - scripts/lint/structure-check.py

3. 配置 CI/CD
   - .github/workflows/architecture-check.yml
   - .git/hooks/pre-commit

4. 创建示例代码展示正确用法
   - src/types/user-types.ts
   - src/repositories/user-repository.ts
   - src/services/user-service.ts
   - src/ui/user-page.tsx

5. 验证 linter 工作
   - 故意创建违规代码
   - 确认 linter 捕获错误
   - 修复代码直到通过
```

### Coding Agent 职责

```
1. 运行 linter 检查当前状态
   npm run lint:layer

2. 实现功能时遵守分层
   - 类型定义 → types/
   - 数据访问 → repositories/
   - 业务逻辑 → services/
   - UI 代码 → ui/

3. 提交前验证
   npm run lint

4. 如果 linter 失败
   - 阅读错误信息
   - 修复违规导入
   - 重新运行直到通过
```

---

## 常见违规与修复

### 违规 1: UI 直接访问 Repository

```typescript
// ❌ 违规代码
// src/ui/user-page.tsx
import { PrismaUserRepository } from '../repositories/prisma/prisma-user-repository';

function UserPage() {
  const repo = new PrismaUserRepository();
  const user = await repo.findById(id);  // 直接访问！
}

// ✅ 修复后
// src/ui/user-page.tsx
import { UserService } from '../services/user-service';

function UserPage() {
  const userService = useService(UserService);
  const user = await userService.getUser(id);  // 通过 Service
}

// src/services/user-service.ts
import { UserRepository } from '../repositories/user-repository';

class UserService {
  constructor(private repo: UserRepository) {}

  async getUser(id: string) {
    return this.repo.findById(id);
  }
}
```

### 违规 2: Repository 导入 Service

```typescript
// ❌ 违规代码
// src/repositories/prisma/prisma-user-repository.ts
import { UserValidationService } from '../../services/user-validation-service';

class PrismaUserRepository {
  validate(user: User) {
    return UserValidationService.validate(user);  // 下层依赖上层！
  }
}

// ✅ 修复后
// 验证应该在 Service 层做
// src/services/user-service.ts
import { UserRepository } from '../repositories/user-repository';
import { UserValidationService } from './user-validation-service';

class UserService {
  constructor(
    private repo: UserRepository,
    private validator: UserValidationService
  ) {}

  async createUser(data: CreateUserInput) {
    this.validator.validate(data);  // 在上层验证
    return this.repo.create(data);
  }
}
```

---

## 架构硬约束的价值

| 场景 | 无约束 | 有硬约束 |
|------|--------|----------|
| Agent 实现功能 | 可能违反架构 | 只能按架构实现 |
| 代码审查 | 需要人工检查 | 自动验证 |
| 新 Agent 加入 | 需要学习规范 | linter 强制执行 |
| 长期维护 | 架构逐渐腐化 | 架构保持一致 |

---

## 渐进式采用

### 阶段 1: 基础（第 1 周）
- 创建目录结构
- 添加 layer-check.py
- 只检查核心规则

### 阶段 2: 完整（第 2 周）
- 添加 naming-check.py
- 添加 structure-check.py
- CI/CD 集成

### 阶段 3: 优化（第 3 周+）
- 添加自定义规则
- 性能优化
- 错误信息改进

---

> **核心洞察**：架构硬约束不是限制 Agent 的创造力，而是确保创造力在正确的方向上。就像护栏保护汽车不冲出道路，架构约束保护代码不偏离设计。

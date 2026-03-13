# Agent Legibility（Agent 可读性）

> OpenAI Harness Engineering 核心概念：优化代码库让 Agent 理解，而非人类审美

---

## 核心原则

### 1. Agent-First 代码组织

**传统代码组织（为人类优化）**:
```
src/
├── utils/              # 各种工具函数混在一起
├── helpers/            # 不知道和 utils 有什么区别
├── misc/               # 不知道放哪里就放这里
└── common/             # 通用的...东西
```

**Agent-Legible 代码组织（为 Agent 优化）**:
```
src/
├── types/              # 所有类型定义
├── config/             # 所有配置
├── repositories/       # 所有数据访问
├── services/           # 所有业务逻辑
├── runtime/            # 所有运行时/启动逻辑
└── ui/                 # 所有 UI 组件
```

**关键区别**：每个目录有单一、明确的职责，Agent 可以立即理解在哪里找什么。

---

## 2. 显式优于隐式

### ❌ 隐式（人类喜欢）
```typescript
// 魔术依赖注入
@Injectable()
class UserService {
  constructor(@Inject('DB') private db) {}  // 哪里定义的？不知道
}

// 全局状态
import { config } from './config';  // 导入的是值还是函数？运行时才知道
```

### ✅ 显式（Agent 喜欢）
```typescript
// 显式依赖
import { Database } from '../repositories/database';

class UserService {
  constructor(private readonly db: Database) {}  // 清楚知道类型
}

// 显式配置
import { loadConfig } from './config';
const config = loadConfig();  // 明确的函数调用
```

---

## 3. 最小化上下文切换

### ❌ 频繁切换（高认知负担）
```typescript
// 在一个文件中处理多个抽象层次
function processUser() {
  // 低层：数据库查询
  const user = db.query('SELECT * FROM users...');

  // 中层：业务逻辑
  if (user.status === 'active') {
    // 高层：UI 展示
    console.log(`Welcome ${user.name}`);
  }
}
```

### ✅ 单一抽象层次（Agent 友好）
```typescript
// service/user.ts - 只处理业务逻辑
class UserService {
  async getActiveUser(id: string): Promise<User> {
    const user = await this.userRepo.findById(id);
    return user.status === 'active' ? user : null;
  }
}

// ui/welcome.ts - 只处理展示
function showWelcome(user: User): void {
  console.log(`Welcome ${user.name}`);
}
```

---

## 4. 自描述文件名

### ❌ 模糊命名
```
src/
├── utils.ts           # 什么都可能有
├── helpers.ts         # 和 utils 一样
├── common.ts          # 什么都"通用"
├── constants.ts       # 1000行常量混在一起
└── types.ts           # 所有类型混在一起
```

### ✅ 描述性命名
```
src/
├── date-utils.ts      # 日期相关工具
├── string-utils.ts    # 字符串相关工具
├── user-types.ts      # 用户相关类型
├── api-types.ts       # API 相关类型
├── http-constants.ts  # HTTP 相关常量
└── error-constants.ts # 错误码常量
```

---

## 5. 垂直切片 vs 水平分层

### ❌ 水平分层（难以找到相关代码）
```
src/
├── controllers/       # 所有控制器
│   ├── user-controller.ts
│   ├── order-controller.ts
│   └── product-controller.ts
├── services/          # 所有服务
│   ├── user-service.ts
│   ├── order-service.ts
│   └── product-service.ts
└── repositories/      # 所有仓库
    ├── user-repository.ts
    ├── order-repository.ts
    └── product-repository.ts
```

### ✅ 垂直切片（相关代码在一起）
```
src/
├── user/              # 用户功能的所有代码
│   ├── user-controller.ts
│   ├── user-service.ts
│   ├── user-repository.ts
│   └── user-types.ts
├── order/             # 订单功能的所有代码
│   ├── order-controller.ts
│   ├── order-service.ts
│   ├── order-repository.ts
│   └── order-types.ts
└── product/           # 产品功能的所有代码
    ├── product-controller.ts
    ├── product-service.ts
    ├── product-repository.ts
    └── product-types.ts
```

**Agent 优势**：处理一个功能时只需要看一个目录。

---

## 6. 可预测的导入路径

### ❌ 不可预测
```typescript
// 从哪里导入？需要搜索才知道
import { Button } from '../../common/components';
import { formatDate } from '../../../utils/helpers';
import { API_URL } from '../../../../config/constants';
```

### ✅ 可预测的路径
```typescript
// 总是从模块根导入
import { Button } from '~/components/Button';
import { formatDate } from '~/utils/date';
import { config } from '~/config';

// 或使用明确的路径约定
import { Button } from '@/components/Button';
import { formatDate } from '@/utils/date';
```

---

## 7. 最小化跨文件依赖

### ❌ 复杂依赖图
```
A.ts → B.ts → C.ts → D.ts
 ↓
E.ts → F.ts → C.ts
```

### ✅ 简单的依赖图
```
A.ts → B.ts
 ↓
C.ts → D.ts

E.ts → F.ts
```

**实现方式**：
- 使用依赖注入
- 使用事件/消息传递
- 避免深层继承链
- 优先组合而非继承

---

## 8. 文档即代码

### ❌ 分离的文档
```
docs/
├── api.md             # 可能已经过时
├── architecture.md    # 可能已经过时
└── setup.md          # 可能已经过时
```

### ✅ 内联文档
```typescript
/**
 * @fileoverview 用户认证服务
 * @description
 * 处理所有用户认证相关的业务逻辑。
 *
 * 依赖：
 * - UserRepository: 用户数据访问
 * - TokenService: JWT 令牌管理
 * - EmailService: 邮件发送
 *
 * 用法：
 * ```typescript
 * const authService = new AuthService(userRepo, tokenService, emailService);
 * const user = await authService.login(email, password);
 * ```
 */
export class AuthService {
  // ...
}
```

---

## Agent 可读性检查清单

### 代码审查时问自己：

1. **Agent 能在 30 秒内理解这个文件的职责吗？**
   - 文件名清晰吗？
   - 目录结构明确吗？

2. **Agent 能找到相关的代码吗？**
   - 相关的代码在一起吗？
   - 导入路径可预测吗？

3. **Agent 能独立修改这个文件吗？**
   - 依赖清晰吗？
   - 副作用明确吗？

4. **Agent 需要理解多少上下文？**
   - 需要看 10 个文件还是 2 个文件？
   - 有隐藏的全局状态吗？

---

## 示例：重构前后对比

### ❌ 重构前（人类可读，Agent 难懂）

```typescript
// src/utils/index.ts
export const utils = {
  format: (v: any) => {/* ... */},
  parse: (v: any) => {/* ... */},
  validate: (v: any) => {/* ... */},
  transform: (v: any) => {/* ... */},
  // ... 50 个函数
};

// src/services/user.ts
import { utils } from '../utils';

class UserService {
  process(data: any) {
    const formatted = utils.format(data);  // 什么类型的格式化？
    const parsed = utils.parse(formatted); // 解析成什么？
    // ...
  }
}
```

### ✅ 重构后（Agent 可读）

```typescript
// src/utils/date-formatter.ts
export function formatDate(date: Date, format: string): string {
  // ...
}

// src/utils/json-parser.ts
export function parseJson<T>(json: string): T {
  // ...
}

// src/services/user.ts
import { formatDate } from '~/utils/date-formatter';
import { parseJson } from '~/utils/json-parser';
import { User, UserInput } from '~/user/user-types';

class UserService {
  process(input: UserInput): User {
    const formatted = formatDate(input.createdAt, 'ISO');
    const parsed = parseJson<User>(input.jsonData);
    // 清晰知道每个函数做什么
  }
}
```

---

> **核心洞察**：当代码为 Agent 优化时，人类也能更容易维护。Agent Legibility 不是降低代码质量，而是提高代码的清晰度和可预测性。

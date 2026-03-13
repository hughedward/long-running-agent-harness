# Long-Running Agent Harness - Best Practices

Comprehensive best practices for production-grade long-running agent harnesses.

---

## Table of Contents

1. [Project Setup](#1-project-setup)
2. [Feature Management](#2-feature-management)
3. [Session Management](#3-session-management)
4. [Code Quality](#4-code-quality)
5. [Testing](#5-testing)
6. [Documentation](#6-documentation)
7. [Common Pitfalls](#7-common-pitfalls)

---

## 1. Project Setup

### 1.1 Directory Structure

```
my-project/
├── .session/                    # Session state (gitignored)
│   └── checkpoints/
├── src/                         # Source code
│   ├── components/
│   ├── pages/
│   └── utils/
├── tests/                       # Test files
│   ├── e2e/
│   └── unit/
├── docs/                        # Documentation
├── features.json                # Feature requirements ⭐
├── claude-progress.txt          # Progress log ⭐
├── init.sh                      # Environment setup ⭐
├── README.md                    # Project readme
├── .gitignore
└── package.json / requirements.txt
```

**Required files** (marked with ⭐):
- `features.json`: All features with testable steps
- `claude-progress.txt`: Session history and current state
- `init.sh`: One-command environment setup

### 1.2 Initializer Agent Checklist

Before finishing, the Initializer Agent should verify:

- [ ] `init.sh` runs successfully
- [ ] `features.json` has comprehensive feature list
- [ ] All features marked as `passes: false`
- [ ] `claude-progress.txt` has session template
- [ ] Git repository initialized with initial commit
- [ ] README.md explains the project
- [ ] .gitignore excludes build artifacts

### 1.3 Environment Script (`init.sh`)

**Best practices**:

```bash
#!/bin/bash
set -e  # Exit on error

echo "🚀 Initializing..."

# 1. Check prerequisites
check_prerequisites() {
    command -v node >/dev/null 2>&1 || { echo "❌ Node.js required"; exit 1; }
    command -v git >/dev/null 2>&1 || { echo "❌ Git required"; exit 1; }
}

# 2. Install dependencies
install_deps() {
    if [ ! -d "node_modules" ]; then
        echo "📦 Installing..."
        npm ci
    fi
}

# 3. Set up environment
setup_env() {
    if [ ! -f ".env.local" ]; then
        echo "⚙️  Creating environment..."
        cp .env.example .env.local
    fi
}

# 4. Start services
start_services() {
    echo "🔥 Starting server..."
    npm run dev &
}

# 5. Health check
health_check() {
    echo "⏳ Waiting for ready..."
    for i in {1..30}; do
        if curl -s http://localhost:3000/health > /dev/null 2>&1; then
            echo "✅ Ready!"
            return 0
        fi
        sleep 1
    done
    echo "❌ Failed to start"
    return 1
}

# Run all
check_prerequisites
install_deps
setup_env
start_services
health_check
```

---

## 2. Feature Management

### 2.1 Writing Good Features

**Good feature**:

```json
{
  "id": "feat-042",
  "category": "auth",
  "priority": "high",
  "description": "User can reset password via email",
  "steps": [
    "Navigate to login page",
    "Click 'Forgot Password' link",
    "Enter registered email address",
    "Click 'Send Reset Link' button",
    "Verify success message appears",
    "Check email inbox for reset link",
    "Click reset link in email",
    "Enter new password",
    "Confirm new password",
    "Verify redirect to login page",
    "Log in with new password"
  ],
  "passes": false,
  "notes": ""
}
```

**Bad feature**:

```json
{
  "id": "feat-042",
  "category": "auth",
  "priority": "high",
  "description": "Password reset works",  // Too vague
  "steps": ["Test password reset"],       // Not actionable
  "passes": false,
  "notes": ""
}
```

### 2.2 Feature Categories

Use consistent categories:

| Category | Description | Examples |
|----------|-------------|----------|
| `ui` | User interface | Layout, styling, components |
| `ux` | User experience | Navigation, feedback, animations |
| `auth` | Authentication | Login, logout, permissions |
| `data` | Data management | CRUD, validation, storage |
| `api` | API endpoints | REST, GraphQL, WebSocket |
| `perf` | Performance | Loading, caching, optimization |
| `sec` | Security | Encryption, sanitization, CSRF |
| `test` | Testing | Unit tests, integration tests |
| `ops` | Operations | Deployment, monitoring, logging |

### 2.3 Priority Levels

- **high**: Core functionality, blockers for other features
- **medium**: Important but not blocking
- **low**: Nice-to-have, edge cases

### 2.4 Feature Lifecycle

```
Draft → Ready → In Progress → Testing → Complete

1. Draft: Initial idea, not yet ready
2. Ready: Clear steps, can be picked up
3. In Progress: Currently being worked on
4. Testing: Implementation done, being verified
5. Complete: Passes all tests
```

---

## 3. Session Management

### 3.1 Session Startup Checklist

Every Coding Agent session should:

1. [ ] Run `pwd` to confirm location
2. [ ] Read `claude-progress.txt` (last 3 sessions)
3. [ ] Read `features.json` (find next feature)
4. [ ] Run `git log --oneline -10` (recent changes)
5. [ ] Run `./init.sh` (start environment)
6. [ ] Perform smoke test (verify basics work)

### 3.2 Session Workflow

```
START
  │
  ▼
┌─────────────────────┐
│ Load Context        │
│ - progress.txt      │
│ - features.json     │
│ - git history       │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Pick Feature        │
│ - Find next failing │
│ - Check priority    │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Start Environment   │
│ - Run init.sh       │
│ - Smoke test        │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Implement           │
│ - Write code        │
│ - Test as you go    │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Verify              │
│ - Run feature steps │
│ - Check edge cases  │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Commit              │
│ - Descriptive msg   │
│ - Reference feature │
└─────────────────────┘
  │
  ▼
┌─────────────────────┐
│ Update Progress     │
│ - Mark feature done │
│ - Log session       │
└─────────────────────┘
  │
  ▼
END
```

### 3.3 Session Duration

**Guidelines**:
- Target: 30-60 minutes per feature
- Maximum: 2 hours (risk of context overflow)
- If exceeding 2 hours: checkpoint and continue in new session

### 3.4 Checkpoint Strategy

Create checkpoints when:
- Feature is partially complete
- Major refactoring done
- Tests passing
- Before attempting risky changes

```bash
# Create checkpoint
git add .
git commit -m "checkpoint: feat-042 - login form UI complete"
```

---

## 4. Code Quality

### 4.1 Commit Message Format

```
feat-042: Implement password reset email flow

- Add ForgotPassword component
- Integrate with /api/auth/reset endpoint
- Add email template for reset link
- Include rate limiting (3 attempts per hour)

Tested:
- ✓ Email sent successfully
- ✓ Link expires after 1 hour
- ✓ Rate limiting works
- ✓ Mobile responsive

Known: Reset email styling needs polish (feat-043)
```

### 4.2 Code Review Checklist

Before committing:

- [ ] Code compiles/builds successfully
- [ ] No console errors
- [ ] Follows project conventions
- [ ] Has appropriate error handling
- [ ] Includes necessary comments
- [ ] Is properly formatted
- [ ] Tests pass
- [ ] Feature works end-to-end

### 4.3 Clean State Requirements

Code should be "main branch ready":

✅ **Acceptable**:
- Feature complete and tested
- Minor TODOs with feature IDs
- Known issues documented

❌ **Not Acceptable**:
- Breaking changes
- Debug code left in
- Test failures
- Uncommitted files
- Temporary workarounds without tickets

---

## 5. Testing

### 5.1 Testing Pyramid

```
       /\
      /  \
     /E2E \      <- Few, comprehensive
    /______\
   /        \
  /Integration\   <- Some, key paths
 /____________\
/              \
/   Unit Tests   \ <- Many, fast
/__________________\
```

### 5.2 End-to-End Testing

**For web apps**:

```typescript
// Example E2E test
async function testPasswordReset() {
  const browser = await chromium.launch();
  const page = await browser.newPage();

  // Step 1: Navigate to login
  await page.goto('http://localhost:3000/login');
  await expect(page).toHaveURL('/login');

  // Step 2: Click forgot password
  await page.click('text=Forgot Password');
  await expect(page).toHaveURL('/forgot-password');

  // Step 3: Enter email
  await page.fill('[name=email]', 'user@example.com');
  await page.click('text=Send Reset Link');

  // Step 4: Verify success
  await expect(page.locator('.success-message')).toBeVisible();

  await browser.close();
}
```

### 5.3 Smoke Tests

Run at session start:

```bash
#!/bin/bash
# smoke-test.sh

echo "Running smoke tests..."

# Test 1: Server responds
if ! curl -sf http://localhost:3000 > /dev/null; then
  echo "❌ Server not responding"
  exit 1
fi

# Test 2: API health
response=$(curl -sf http://localhost:3000/api/health || echo "")
if [ -z "$response" ]; then
  echo "❌ API health check failed"
  exit 1
fi

# Test 3: Database connection
if ! curl -sf http://localhost:3000/api/health/db > /dev/null; then
  echo "❌ Database connection failed"
  exit 1
fi

echo "✅ All smoke tests passed"
```

### 5.4 Testing Best Practices

1. **Test like a user**: Click buttons, fill forms, navigate
2. **Test the unhappy path**: Errors, invalid input, edge cases
3. **Test across viewports**: Desktop, tablet, mobile
4. **Test with real data**: Not just mocks
5. **Screenshot on failure**: Helps debug

---

## 6. Documentation

### 6.1 Progress Log Format

```markdown
### 2025-01-15 14:30 UTC - Session #5
- **Agent**: Coding
- **Feature**: feat-042 (Password reset)
- **Summary**: Implemented email-based password reset flow
- **Commits**:
  - `a1b2c3d` Add ForgotPassword component
  - `e4f5g6h` Integrate with auth API
  - `i7j8k9l` Add email template
- **Status**: ✅ Complete
- **Notes**:
  - Used SendGrid for email delivery
  - Rate limited to 3 requests per hour
  - Mobile tested and working
```

### 6.2 Code Documentation

```typescript
/**
 * Sends password reset email to user
 * @param email - User's registered email address
 * @returns Promise resolving to send status
 * @throws {RateLimitError} If too many requests
 * @throws {NotFoundError} If email not registered
 */
async function sendPasswordReset(email: string): Promise<SendStatus> {
  // Implementation
}
```

### 6.3 Architecture Decision Records (ADRs)

For significant decisions:

```markdown
# ADR-001: Password Reset via Email

## Status
Accepted

## Context
Need to allow users to reset forgotten passwords securely.

## Decision
Use email-based reset with time-limited tokens.

## Consequences
- ✅ Familiar UX
- ✅ Secure (tokens expire)
- ⚠️ Dependency on email service
- ⚠️ Users without email access can't reset
```

---

## 7. Common Pitfalls

### 7.1 Anti-Patterns

❌ **One-shotting**: Trying to build everything at once
✅ **Solution**: One feature per session

❌ **Vague features**: "Make it work"
✅ **Solution**: Clear, testable steps

❌ **Skipping tests**: "It looks fine"
✅ **Solution**: End-to-end verification

❌ **Poor commits**: "fix stuff"
✅ **Solution**: Descriptive, reference feature

❌ **No progress log**: "I'll remember"
✅ **Solution**: Document every session

❌ **Leaving mess**: "I'll clean up later"
✅ **Solution**: Clean state before ending

### 7.2 Warning Signs

Watch for these during sessions:

- Agent is confused about what to do next
- Multiple features being changed at once
- Tests not passing before commit
- Context window filling up
- Agent repeating same steps
- Environment in broken state

**When you see these**: Stop, reassess, document, commit.

### 7.3 Recovery Strategies

**If agent gets stuck**:

1. Check progress log for context
2. Run smoke tests
3. Review recent commits
4. If stuck > 10 minutes: commit current work, start fresh session

**If feature is too big**:

1. Commit current progress
2. Decompose into sub-features
3. Update features.json
4. Continue with smaller scope

**If tests keep failing**:

1. Check if environment is working
2. Review recent changes
3. Consider git bisect to find breaking change
4. Document issue, mark feature blocked

---

## Quick Reference

### Session Checklist

```markdown
- [ ] Read claude-progress.txt
- [ ] Read features.json
- [ ] Run init.sh
- [ ] Smoke test
- [ ] Pick one feature
- [ ] Implement
- [ ] Test end-to-end
- [ ] Commit with message
- [ ] Update features.json
- [ ] Update claude-progress.txt
```

### Feature Template

```json
{
  "id": "feat-XXX",
  "category": "category",
  "priority": "high|medium|low",
  "description": "Clear description",
  "steps": [
    "Step 1...",
    "Step 2...",
    "Step 3..."
  ],
  "passes": false,
  "notes": ""
}
```

### Commit Template

```
feat-XXX: Brief description

- Change 1
- Change 2

Tested:
- ✓ Test 1
- ✓ Test 2

Known: Any issues or next steps
```

---

Remember: The goal is **sustainable, incremental progress**. Each session should leave the project better than it started, with clear documentation for the next session.

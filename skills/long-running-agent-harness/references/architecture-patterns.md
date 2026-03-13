# Long-Running Agent Harness - Architecture Patterns

This reference document provides detailed architectural patterns for building production-grade long-running agent harnesses.

---

## Table of Contents

1. [Two-Agent Pattern](#1-two-agent-pattern)
2. [Context Window Management](#2-context-window-management)
3. [Session Continuity](#3-session-continuity)
4. [Progress Tracking](#4-progress-tracking)
5. [Testing Strategies](#5-testing-strategies)
6. [Error Recovery](#6-error-recovery)

---

## 1. Two-Agent Pattern

The two-agent pattern is the foundational architecture for long-running agent projects.

### 1.1 Initializer Agent

**Purpose**: Set up the environment and create the roadmap

**Responsibilities**:
- Create comprehensive feature list
- Set up development environment
- Initialize git repository
- Create documentation templates
- Establish project conventions

**Prompt Template**:
```
You are the Initializer Agent. Your job is to set up the environment for a long-running project.

TASK: Set up the initial environment for {PROJECT_DESCRIPTION}

REQUIRED OUTPUTS:
1. init.sh - Environment setup script
2. features.json - Comprehensive feature list
3. claude-progress.txt - Initial progress log
4. README.md - Project documentation
5. Initial git commit

CONSTRAINTS:
- Do NOT implement any features yet
- Focus on scaffolding and documentation
- Make sure the next agent can understand what needs to be built
- Test that init.sh actually works before finishing
```

### 1.2 Coding Agent

**Purpose**: Make incremental progress on features

**Responsibilities**:
- Read and understand current state
- Pick one feature to implement
- Test end-to-end
- Commit with descriptive message
- Update progress log

**Prompt Template**:
```
You are the Coding Agent. Your job is to make incremental progress.

SESSION STARTUP (ALWAYS DO FIRST):
1. Run `pwd` to confirm working directory
2. Read `claude-progress.txt` to understand current state
3. Read `features.json` to see what features exist
4. Run `git log --oneline -10` to see recent work
5. Run `./init.sh` to start the environment
6. Perform basic smoke test

YOUR TASK:
- Choose ONE failing feature from features.json
- Implement it completely
- Test it end-to-end
- Mark it as passing in features.json
- Commit with descriptive message
- Update claude-progress.txt

RULES:
- Work on ONE feature at a time
- Leave code in "main branch ready" state
- Use git to revert if you break something
- Test like a human user would
- Do not mark features as passing until fully verified
```

---

## 2. Context Window Management

### 2.1 The Problem

Agents have limited context windows (typically 100k-200k tokens). Long-running projects require working across many sessions.

### 2.2 Solutions

#### A. Progressive Disclosure
Only load essential context at session start:

```
Essential (always load):
- features.json (current state)
- claude-progress.txt (last 3 sessions)
- init.sh (understand environment)

On-demand (load when needed):
- Full git history
- Source code of completed features
- Archived progress logs
```

#### B. Context Compaction
Regularly compact context to remove redundant information:

```typescript
class ContextCompactor {
  async compact(session: Session): Promise<Session> {
    // Remove completed feature details
    // Summarize code changes
    // Keep only relevant error messages
    // Archive old progress entries
  }
}
```

#### C. Smart Loading
Load only what the agent needs:

```typescript
class SmartLoader {
  async loadForFeature(featureId: string): Promise<Context> {
    const feature = await this.loadFeature(featureId);
    const relatedFiles = await this.findRelatedFiles(feature);
    const recentChanges = await this.getRecentGitChanges(10);

    return {
      feature,
      files: relatedFiles,
      changes: recentChanges
    };
  }
}
```

---

## 3. Session Continuity

### 3.1 State Persistence

Key principle: Every session must be able to understand the state without prior context.

#### Artifacts Pattern

```
Session N-1                      Session N
┌──────────────┐                ┌──────────────┐
│ Agent works  │                │ Read artifacts│
│ on feature   │ ────────────>  │ Understand   │
│              │   Artifacts    │ state        │
│ Creates      │                │ Continue     │
│ artifacts    │                │ work         │
└──────────────┘                └──────────────┘
```

#### Required Artifacts

1. **features.json**: Source of truth for work remaining
2. **claude-progress.txt**: Human-readable session history
3. **Git history**: Code changes with context
4. **init.sh**: Reproducible environment setup

### 3.2 Checkpoint Pattern

Save checkpoints during long sessions:

```typescript
interface Checkpoint {
  id: string;
  timestamp: string;
  featureId: string;
  commitHash: string;
  testResults: TestResult[];
  notes: string;
}

class CheckpointManager {
  async createCheckpoint(featureId: string): Promise<Checkpoint> {
    // Commit current work
    const commitHash = await this.commit("Checkpoint: " + featureId);

    // Run tests
    const testResults = await this.runTests();

    // Save checkpoint
    const checkpoint: Checkpoint = {
      id: `checkpoint-${Date.now()}`,
      timestamp: new Date().toISOString(),
      featureId,
      commitHash,
      testResults,
      notes: "Auto-generated checkpoint"
    };

    await this.saveCheckpoint(checkpoint);
    return checkpoint;
  }
}
```

---

## 4. Progress Tracking

### 4.1 Feature List Structure

```json
{
  "version": "1.0.0",
  "project": "My Project",
  "features": [
    {
      "id": "feat-001",
      "category": "ui",
      "priority": "high",
      "description": "Clear, actionable description",
      "steps": [
        "Step 1: Do something",
        "Step 2: Verify something",
        "Step 3: Check result"
      ],
      "passes": false,
      "notes": ""
    }
  ],
  "completed_count": 0,
  "total_count": 1
}
```

### 4.2 Progress Log Structure

```markdown
# Project Progress Log

## Session History

### 2025-01-15 10:00 UTC - Session #1 (Initializer)
- **Agent**: Initializer
- **Feature**: N/A
- **Summary**: Set up project structure
- **Commits**: `abc123`
- **Status**: ✅ Complete
- **Notes**: Environment ready

## Current State
- **Last Session**: #1
- **Completed Features**: 0/100
- **Next Priority**: feat-001
- **Known Issues**: None
- **Environment Status**: ✅ Operational
```

### 4.3 Progress Visualization

```
Progress: [████░░░░░░░░░░░░░░░░] 20% (20/100 features)

By Category:
- UI: [████████░░] 80% (8/10)
- API: [████░░░░░░] 40% (4/10)
- Auth: [░░░░░░░░░░] 0% (0/10)

By Priority:
- High: [██████████] 100% (10/10)
- Medium: [░░░░░░░░░░] 0% (0/50)
- Low: [░░░░░░░░░░] 0% (0/40)
```

---

## 5. Testing Strategies

### 5.1 End-to-End Testing

For web applications, use browser automation:

```typescript
class E2ETester {
  async testFeature(feature: Feature): Promise<TestResult> {
    const browser = await chromium.launch();
    const page = await browser.newPage();

    for (const step of feature.steps) {
      const result = await this.executeStep(page, step);
      if (!result.passed) {
        await browser.close();
        return result;
      }
    }

    await browser.close();
    return { passed: true };
  }

  private async executeStep(page: Page, step: string): Promise<StepResult> {
    // Natural language step execution
    if (step.includes("Navigate to")) {
      const url = this.extractUrl(step);
      await page.goto(url);
      return { passed: true };
    }

    if (step.includes("Click")) {
      const selector = this.extractElement(step);
      await page.click(selector);
      return { passed: true };
    }

    if (step.includes("Verify")) {
      const condition = this.extractCondition(step);
      const passed = await this.verifyCondition(page, condition);
      return { passed };
    }
  }
}
```

### 5.2 Smoke Testing

Quick health checks at session start:

```bash
#!/bin/bash
# smoke-test.sh

echo "Running smoke tests..."

# Test 1: Server is running
if ! curl -s http://localhost:3000 > /dev/null; then
    echo "❌ FAIL: Server not responding"
    exit 1
fi

# Test 2: Database is accessible
if ! curl -s http://localhost:3000/api/health > /dev/null; then
    echo "❌ FAIL: API health check failed"
    exit 1
fi

# Test 3: Key feature works
if ! curl -s http://localhost:3000/api/features | grep -q "features"; then
    echo "❌ FAIL: Features endpoint not working"
    exit 1
fi

echo "✅ All smoke tests passed"
```

### 5.3 Regression Testing

```typescript
class RegressionTester {
  async runRegressionTests(): Promise<TestReport> {
    const features = await this.loadCompletedFeatures();
    const results: TestResult[] = [];

    for (const feature of features) {
      const result = await this.testFeature(feature);
      results.push(result);

      if (!result.passed) {
        console.error(`❌ Regression: ${feature.id} - ${feature.description}`);
      }
    }

    return {
      total: results.length,
      passed: results.filter(r => r.passed).length,
      failed: results.filter(r => !r.passed).length,
      results
    };
  }
}
```

---

## 6. Error Recovery

### 6.1 Common Failure Modes

| Failure | Detection | Recovery |
|---------|-----------|----------|
| Session timeout | Timeout exception | Restart from last checkpoint |
| Context overflow | Token count check | Compact and continue |
| Code regression | Test failure | Git revert to last good commit |
| Environment issue | Smoke test failure | Re-run init.sh |
| Agent confusion | No progress after N steps | Review progress log, reset |

### 6.2 Recovery Strategies

#### Strategy 1: Checkpoint Rollback

```typescript
class RecoveryManager {
  async recoverFromFailure(error: Error): Promise<RecoveryAction> {
    const lastCheckpoint = await this.getLastCheckpoint();

    if (lastCheckpoint) {
      // Rollback to checkpoint
      await this.gitCheckout(lastCheckpoint.commitHash);
      await this.updateProgress("Rolled back to checkpoint");
      return { action: "rollback", target: lastCheckpoint };
    }

    // No checkpoint, try other strategies
    return await this.attemptAlternativeRecovery(error);
  }
}
```

#### Strategy 2: Feature Decomposition

When a feature is too complex:

```
Original: feat-042 (complex feature)
├─ feat-042a (sub-task 1)
├─ feat-042b (sub-task 2)
└─ feat-042c (sub-task 3)
```

Update features.json:

```json
{
  "id": "feat-042",
  "description": "Complex feature [DECOMPOSED]",
  "passes": false,
  "notes": "Decomposed into sub-features 042a, 042b, 042c"
}
```

#### Strategy 3: Human Escalation

When automated recovery fails:

```typescript
class EscalationManager {
  async escalate(featureId: string, error: Error): Promise<void> {
    await this.createEscalationIssue({
      featureId,
      error: error.message,
      context: await this.gatherContext(),
      suggestions: await this.generateSuggestions()
    });

    // Mark feature as blocked
    await this.updateFeature(featureId, {
      passes: false,
      notes: `BLOCKED: ${error.message}. Awaiting human intervention.`
    });
  }
}
```

### 6.3 Self-Healing Patterns

```typescript
class SelfHealingHarness {
  async runWithRecovery(agent: Agent, feature: Feature): Promise<Result> {
    const maxRetries = 3;
    let lastError: Error | null = null;

    for (let attempt = 1; attempt <= maxRetries; attempt++) {
      try {
        const result = await agent.run(feature);

        if (result.success) {
          return result;
        }

        // Agent completed but feature not verified
        lastError = new Error("Feature verification failed");

      } catch (error) {
        lastError = error as Error;

        // Attempt recovery
        const recovered = await this.attemptRecovery(error);
        if (!recovered) {
          break; // Recovery failed, escalate
        }
      }
    }

    // All retries exhausted
    throw new Error(
      `Failed after ${maxRetries} attempts: ${lastError?.message}`
    );
  }
}
```

---

## Summary

Key takeaways for building effective long-running agent harnesses:

1. **Two-Agent Architecture**: Initializer sets up, Coding agent iterates
2. **Comprehensive Feature Lists**: JSON format, all marked failing initially
3. **Clear Artifacts**: Progress logs, git commits, structured state
4. **Incremental Progress**: One feature per session maximum
5. **End-to-End Testing**: Test like a human user
6. **Clean Session Ends**: Working code, descriptive commits
7. **Recovery Mechanisms**: Checkpoints, rollbacks, escalation

Remember: The goal is to make each new session as productive as if the agent had perfect memory of all previous sessions.

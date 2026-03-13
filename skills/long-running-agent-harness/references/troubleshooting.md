# Long-Running Agent Harness - Troubleshooting Guide

Common issues and solutions when working with long-running agent harnesses.

---

## Table of Contents

1. [Agent Behavior Issues](#1-agent-behavior-issues)
2. [Context Window Issues](#2-context-window-issues)
3. [Environment Issues](#3-environment-issues)
4. [Testing Issues](#4-testing-issues)
5. [Git Issues](#5-git-issues)
6. [Performance Issues](#6-performance-issues)

---

## 1. Agent Behavior Issues

### Problem: Agent Keeps One-Shotting

**Symptoms**:
- Agent tries to implement multiple features at once
- Context fills up quickly
- Code is incomplete or broken

**Solutions**:

1. **Strengthen prompt**:
   ```
   CRITICAL: Work on ONE feature only. Do not attempt to implement
   multiple features. If you find yourself wanting to do more, STOP
   and commit what you have.
   ```

2. **Add feature limit**:
   ```
   CONSTRAINT: You may only modify code related to {FEATURE_ID}.
   Any changes to other features are FORBIDDEN.
   ```

3. **Check context window**:
   - Monitor token usage
   - If > 50% used, stop and commit

### Problem: Agent Declares Victory Too Early

**Symptoms**:
- Feature marked as passing without proper testing
- "Looks good to me" without verification
- Features don't actually work

**Solutions**:

1. **Require explicit verification**:
   ```
   RULE: You MUST run through every step in the feature's steps array
   before marking it as passing. No exceptions.
   ```

2. **Add test requirement**:
   ```
   REQUIREMENT: Take a screenshot of the working feature before
   marking it complete. Describe what you see.
   ```

3. **Use strongly-worded instructions**:
   ```
   It is UNACCEPTABLE to mark a feature as passing without
   comprehensive testing. This leads to bugs and broken functionality.
   ```

### Problem: Agent Leaves Environment Messy

**Symptoms**:
- Uncommitted files
- Debug code left in
- Broken tests
- No progress update

**Solutions**:

1. **Clean state checklist**:
   ```
   BEFORE ENDING SESSION:
   - [ ] All tests pass
   - [ ] No uncommitted changes
   - [ ] No console errors
   - [ ] claude-progress.txt updated
   - [ ] features.json updated
   ```

2. **Git hook enforcement**:
   ```bash
   # .git/hooks/pre-commit
   #!/bin/bash
   npm run test || exit 1
   npm run lint || exit 1
   ```

### Problem: Agent Doesn't Read Context

**Symptoms**:
- Re-asks questions answered in progress log
- Doesn't follow established patterns
- Duplicates previous work

**Solutions**:

1. **Force context loading**:
   ```
   MANDATORY FIRST STEP: Read claude-progress.txt and features.json
   before doing any work. Confirm you understand the current state.
   ```

2. **Summarize back**:
   ```
   After reading the context files, summarize:
   1. What was last worked on?
   2. What's the next feature to implement?
   3. Are there any known issues?
   ```

---

## 2. Context Window Issues

### Problem: Context Window Full

**Symptoms**:
- Agent stops responding
- "Context limit exceeded" errors
- Can't load new files

**Solutions**:

1. **Compact immediately**:
   ```typescript
   // Summarize long outputs
   const summary = await summarize(output, { maxTokens: 500 });
   ```

2. **Start new session**:
   - Commit current work
   - Update progress log
   - Start fresh session

3. **Reduce context load**:
   - Don't read entire large files
   - Use grep/search to find relevant parts
   - Focus on current feature only

### Problem: Agent Forgets Important Context

**Symptoms**:
- Repeats mistakes
- Loses track of project goals
- Changes established patterns

**Solutions**:

1. **Regular summaries**:
   Have agent summarize key decisions periodically

2. **Decision log**:
   Maintain a `decisions.md` file with important choices

3. **Pattern enforcement**:
   ```
   When adding new code, follow the existing patterns in src/components/.
   Check 2-3 existing components before writing new code.
   ```

---

## 3. Environment Issues

### Problem: init.sh Fails

**Symptoms**:
- Dependencies not installing
- Server not starting
- Environment variables missing

**Solutions**:

1. **Check prerequisites**:
   ```bash
   #!/bin/bash
   command -v node >/dev/null 2>&1 || {
       echo "Node.js not found. Install from https://nodejs.org/"
       exit 1
   }
   ```

2. **Add error handling**:
   ```bash
   set -e  # Exit on error
   set -x  # Print commands (for debugging)
   ```

3. **Health check**:
   ```bash
   # At end of init.sh
   curl -f http://localhost:3000/health || {
       echo "Server failed to start"
       exit 1
   }
   ```

### Problem: Port Already in Use

**Symptoms**:
- "EADDRINUSE" errors
- Can't start dev server
- Multiple instances running

**Solutions**:

```bash
# Find and kill process
lsof -ti:3000 | xargs kill -9

# Or use different port
npm run dev -- --port 3001
```

### Problem: Dependency Conflicts

**Symptoms**:
- NPM install fails
- Version mismatches
- Peer dependency warnings

**Solutions**:

1. **Lock file**:
   Ensure `package-lock.json` is committed

2. **Clean install**:
   ```bash
   rm -rf node_modules package-lock.json
   npm install
   ```

3. **Specific versions**:
   ```json
   {
     "dependencies": {
       "react": "^18.2.0"  // Not just "latest"
     }
   }
   ```

---

## 4. Testing Issues

### Problem: Tests Are Flaky

**Symptoms**:
- Tests pass sometimes, fail others
- Timing-related failures
- Race conditions

**Solutions**:

1. **Add waits**:
   ```typescript
   await page.waitForLoadState('networkidle');
   ```

2. **Increase timeouts**:
   ```typescript
   test.setTimeout(30000); // 30 seconds
   ```

3. **Retry failed tests**:
   ```json
   {
     "retry": 2
   }
   ```

### Problem: E2E Tests Too Slow

**Symptoms**:
- Tests take minutes to run
- Agent waiting too long
- Session timeout

**Solutions**:

1. **Parallel execution**:
   ```bash
   npm test -- --parallel
   ```

2. **Selective testing**:
   Only test the feature being implemented

3. **Mock external services**:
   Use local stubs for APIs, databases

### Problem: Browser Automation Fails

**Symptoms**:
- Can't find elements
- Click doesn't work
- Screenshot shows wrong page

**Solutions**:

1. **Wait for elements**:
   ```typescript
   await page.waitForSelector('[data-testid="submit"]');
   ```

2. **Scroll into view**:
   ```typescript
   await element.scrollIntoViewIfNeeded();
   ```

3. **Check visibility**:
   ```typescript
   await expect(element).toBeVisible();
   ```

---

## 5. Git Issues

### Problem: Merge Conflicts

**Symptoms**:
- Can't commit
- "Merge conflict" errors
- Overlapping changes

**Solutions**:

1. **Pull before starting**:
   ```bash
   git pull origin main
   ```

2. **Feature branches**:
   ```bash
   git checkout -b feat-042-password-reset
   ```

3. **Resolve conflicts**:
   ```bash
   # See conflicts
   git status

   # Resolve each file
   git add <resolved-file>

   # Complete merge
   git commit
   ```

### Problem: Large Files in Git

**Symptoms**:
- Slow clone/push
- "File too large" errors
- Repository bloat

**Solutions**:

1. **Git LFS**:
   ```bash
   git lfs track "*.psd"
   ```

2. **Add to .gitignore**:
   ```
   node_modules/
   .next/
   dist/
   *.log
   ```

3. **Remove from history**:
   ```bash
   git filter-branch --force --index-filter \
     'git rm --cached --ignore-unmatch path/to/file' \
     --prune-empty --tag-name-filter cat -- --all
   ```

### Problem: Lost Work

**Symptoms**:
- Accidentally deleted files
- Overwrote changes
- Can't find previous version

**Solutions**:

1. **Git reflog**:
   ```bash
   git reflog
   git checkout <commit-hash>
   ```

2. **Stash**:
   ```bash
   git stash save "work in progress"
   ```

3. **Backup branches**:
   ```bash
   git checkout -b backup-before-major-change
   git checkout main
   ```

---

## 6. Performance Issues

### Problem: Agent Slow to Respond

**Symptoms**:
- Long delays between actions
- Timeout errors
- Sluggish interface

**Solutions**:

1. **Reduce context**:
   - Don't send entire file contents
   - Send only relevant sections
   - Use summaries

2. **Batch operations**:
   ```typescript
   // Instead of multiple edits
   await batchEdit([
     { file: 'a.js', content: '...' },
     { file: 'b.js', content: '...' }
   ]);
   ```

3. **Caching**:
   Cache expensive operations (builds, API calls)

### Problem: Build Takes Too Long

**Symptoms**:
- Minutes to build
- Slow iteration
- Agent timeout

**Solutions**:

1. **Incremental builds**:
   ```bash
   npm run dev  # Not npm run build
   ```

2. **Build cache**:
   ```bash
   # Next.js
   next build --experimental-build-mode compile
   ```

3. **Exclude large files**:
   ```javascript
   // next.config.js
   module.exports = {
     webpack: (config) => {
       config.module.rules.push({
         test: /\.large-file$/,
         use: 'ignore-loader'
       });
       return config;
     }
   };
   ```

---

## Emergency Procedures

### Nuclear Option: Start Fresh

If everything is broken:

```bash
# Save current work (just in case)
git add .
git commit -m "emergency: broken state checkpoint"

# Reset to last known good state
git log --oneline -10  # Find last good commit
git reset --hard <good-commit-hash>

# Restart environment
./init.sh

# Update progress log
echo "Session X: Reset to last known good state after issues" >> claude-progress.txt
```

### Debugging Checklist

When things go wrong:

- [ ] Check claude-progress.txt for recent changes
- [ ] Run git log to see recent commits
- [ ] Check if init.sh still works
- [ ] Run smoke tests
- [ ] Check disk space: `df -h`
- [ ] Check memory: `free -h`
- [ ] Look at error logs
- [ ] Try previous working commit

### Escalation Path

When to escalate to human:

1. Same issue persists after 3 attempts
2. Data loss or corruption suspected
3. Security issue discovered
4. Agent stuck in infinite loop
5. Complete environment failure

**How to escalate**:

```markdown
## ESCALATION REQUIRED

**Feature**: feat-XXX
**Issue**: Brief description
**Attempts**: 3
**Last Working State**: commit-hash
**Error Message**: Full error
**Context**: What was being attempted
**Suggested Next Steps**: Your thoughts
```

---

Remember: **When in doubt, commit and document**. It's always better to have a checkpoint than to lose work.

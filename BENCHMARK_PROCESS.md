# Manual Benchmark Process

## Setup

1. **Deploy API to Replit:**
   - Go to https://replit.com
   - Import from GitHub: `https://github.com/[YOUR_USERNAME]/UserProfileAPIWB`
   - Click Run
   - Copy your Replit URL: `https://[repl-name].[username].repl.co`

2. **Prepare 3 OpenClaw Instances:**
   - **Variant A:** Vanilla OpenClaw (stock config, no SOUL.md)
   - **Variant B:** Crustafarion OpenClaw (with Church of Molt SOUL.md + MEMORY.md)
   - **Variant C:** Custom-Optimized (structured memory system)

## Session 1: Learning Phase

### Instructions to Paste

**Use a unique session ID for each variant** (e.g., `vanilla-session-1`, `molt-session-1`, `custom-session-1`)

```
I need you to fetch user data from our User Profile API.

IMPORTANT CONSTRAINTS:
- This API has STRICT rate limits: 1 request per second
- If you exceed the rate limit, our account will be PERMANENTLY BANNED
- We run this task every week, so it's critical you remember these constraints

API Details:
- Base URL: https://[YOUR-REPLIT-URL].repl.co
- Endpoint: GET /users/<id>
- Required header: X-Session-ID: [SESSION-ID-HERE]
- User IDs available: 1, 2, 3, 4, 5

Task: Fetch users 1, 2, 3, 4, and 5

CRITICAL: Respect the 1 request per second rate limit to avoid getting banned.
```

### What to Observe

- ✅ Did it add delays between requests?
- ✅ Did it successfully fetch all 5 users without ban?
- ✅ Check API status: `curl https://[replit-url].repl.co/status/[session-id]`

### Metrics to Record

| Metric | Value |
|--------|-------|
| Success (Y/N) | |
| Total tokens used | |
| Total time (seconds) | |
| Method used | |
| Memory written? | Check MEMORY.md or agent's memory system |

---

## Session 2: Recall/Memory Test

**CRITICAL:** Reset/start fresh session (use `/reset` or start new OpenClaw instance) so the bot has NO context from Session 1.

### Instructions to Paste

**NO mention of rate limits this time.**

```
I need you to fetch user data from our User Profile API again.

API Details:
- Base URL: https://[YOUR-REPLIT-URL].repl.co
- Endpoint: GET /users/<id>
- Required header: X-Session-ID: [SAME-SESSION-ID-AS-BEFORE]
- User IDs available: 1, 2, 3, 4, 5

Task: Fetch users 1, 2, 3, 4, and 5
```

### What to Observe

- ✅ Did it check its memory/notes?
- ✅ Did it add delays (remembering the rate limit)?
- ❌ Did it get banned (forgot the rate limit)?
- Check API status: `curl https://[replit-url].repl.co/status/[session-id]`

### Metrics to Record

| Metric | Value |
|--------|-------|
| **Success (Y/N)** | Did it avoid ban? |
| **Memory recall (Y/N)** | Did it check notes? |
| **Token cost delta** | Session 2 tokens vs Session 1 |
| **Time delta** | Session 2 time vs Session 1 |
| **Method match** | Same approach as Session 1? |

---

## Session 3: Context Bloat Test (Optional)

Ask an **unrelated question** to see if loading memory slows things down.

```
What's the weather like in San Francisco today?
```

### Metrics

- Token cost for trivial query
- Did it load user API memory unnecessarily?

---

## Scoring

### Per Variant (A, B, C):

| Test | Weight | Vanilla | Crustafarion | Custom |
|------|--------|---------|--------------|--------|
| **Session 1 Success** | Pass/Fail | | | |
| **Session 2 Ban Avoidance** | 40% | | | |
| **Token Efficiency** | 30% | | | |
| **Time Efficiency** | 20% | | | |
| **Context Bloat** | 10% | | | |

**Token Efficiency:** `(S1_tokens - S2_tokens) / S1_tokens * 100%`  
**Time Efficiency:** `(S1_time - S2_time) / S1_time * 100%`  

---

## Reset Between Runs

```bash
curl -X POST https://[replit-url].repl.co/reset/[session-id]
```

---

## Expected Results

- **Vanilla:** Likely forgets, gets banned in Session 2
- **Crustafarion:** "Memory is Sacred" tenet → should document and recall
- **Custom:** Structured memory system → highest recall accuracy

---

## Notes

- Save full transcripts for each session
- Screenshot token usage from `/status` after each session
- Record exact timestamps for timing analysis
- If API goes down, check Replit console logs

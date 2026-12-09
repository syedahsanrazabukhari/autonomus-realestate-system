# LuxeHomes Development Skills

This directory contains 7 specialized skills designed to accelerate LuxeHomes development. Each skill captures best practices, patterns, and workflows specific to the project.

## 📋 Available Skills

### 1. **luxehomes-agent-builder**
Create new OpenAI Agents SDK agents following LuxeHomes patterns.

**Use when:**
- Creating new specialist agents (mortgage calculator, neighborhood expert, etc.)
- Adding handoffs between agents
- Implementing bilingual conversation (Urdu/English)
- Integrating guardrails and function tools

**Key features:**
- Dynamic instructions pattern (context-aware)
- Bilingual support templates
- Handoff configuration
- Tool integration guidelines
- Voice agent considerations

---

### 2. **luxehomes-function-tool**
Build function tools for agents to interact with database, APIs, and services.

**Use when:**
- Adding database operations (save, search, update)
- Integrating external APIs (Google Places, payment gateways)
- Creating calculation tools (mortgage, ROI, lead scoring)
- Building notification tools (WhatsApp, email)
- Implementing human-in-the-loop workflows

**Key features:**
- Database operation patterns
- Search and query optimization
- Notification integration (fire-and-forget)
- Context updates
- Error handling

---

### 3. **luxehomes-endpoint-builder**
Create FastAPI endpoints following project architecture.

**Use when:**
- Adding new API routes (GET, POST, PATCH, DELETE)
- Building admin dashboard APIs
- Creating WebSocket endpoints
- Implementing JWT authentication
- Adding request/response validation

**Key features:**
- Public vs protected endpoint patterns
- JWT authentication setup
- Chat endpoint (agent integration)
- WebSocket for voice agent
- Pydantic schema validation

---

### 4. **luxehomes-flow-tester**
Test end-to-end workflows to ensure system reliability.

**Use when:**
- Testing lead capture flow
- Verifying agent handoffs
- Validating property search
- Checking notification delivery
- Pre-deployment validation
- Debugging multi-agent conversations

**Key features:**
- Automated test scripts
- Manual testing scenarios
- Performance testing
- Integration testing
- Pre-deployment checklist

---

### 5. **luxehomes-database-model**
Create SQLAlchemy models and Alembic migrations.

**Use when:**
- Adding new database tables
- Modifying existing schemas
- Creating relationships between models
- Adding indexes for performance
- Implementing soft deletes
- Generating and applying migrations

**Key features:**
- Model structure patterns
- Relationship configuration (one-to-many, many-to-many)
- Index optimization
- Safe migration practices
- Rollback strategies

---

### 6. **luxehomes-guardrail-creator**
Build input/output guardrails for safe conversations.

**Use when:**
- Blocking off-topic messages
- Preventing data leaks
- Filtering inappropriate content
- Implementing compliance checks
- Adding PII protection
- Rate limiting

**Key features:**
- Input guardrail patterns
- Output safety checks
- Real estate relevance filtering
- PII protection
- Performance optimization

---

### 7. **luxehomes-notification-template**
Create WhatsApp and email notification templates.

**Use when:**
- Building drip campaign messages
- Designing email layouts
- Creating instant notifications
- Implementing A/B testing
- Adding personalization
- Managing opt-outs

**Key features:**
- WhatsApp message templates
- HTML email templates
- 7-day drip campaign
- Bilingual templates (Urdu/English)
- A/B testing framework

---

## 🚀 Quick Start Guide

### Using Skills in Claude Code

Skills are automatically available when you're working in this project. Simply describe what you want to do, and Claude will use the appropriate skill:

**Examples:**

```
"Create a new agent for mortgage calculations"
→ Uses: luxehomes-agent-builder

"Add a function tool to search properties by neighborhood"
→ Uses: luxehomes-function-tool

"Create an API endpoint to get lead analytics"
→ Uses: luxehomes-endpoint-builder

"Test the complete lead capture flow"
→ Uses: luxehomes-flow-tester

"Add a reviews table to the database"
→ Uses: luxehomes-database-model

"Create a guardrail to block spam messages"
→ Uses: luxehomes-guardrail-creator

"Design a WhatsApp message for day 3 of the drip campaign"
→ Uses: luxehomes-notification-template
```

### Skill Workflow

Most skills follow this workflow:

1. **Understand requirements** - Skill asks clarifying questions if needed
2. **Generate code** - Creates files following project patterns
3. **Explain implementation** - Shows what was created and why
4. **Test guidance** - Provides testing instructions
5. **Next steps** - Suggests what to do next

---

## 📚 Implementation Order

Follow the blueprint's implementation order (Section 15), using these skills:

### Phase 1: Foundation (Steps 1-4)
- **Step 1-2**: Manual setup (uv, folders, .env)
- **Step 3**: Use `luxehomes-database-model` for models
- **Step 4**: Manual FastAPI setup

### Phase 2: Core Backend (Steps 5-9)
- **Step 5**: Use `luxehomes-endpoint-builder` for properties router
- **Step 6**: Use `luxehomes-function-tool` for all tools
- **Step 7**: Use `luxehomes-agent-builder` for all agents
- **Step 8**: Use `luxehomes-guardrail-creator` for guardrails
- **Step 9**: Use `luxehomes-endpoint-builder` for chat router

### Phase 3: Services (Steps 10-11)
- **Step 10**: Use `luxehomes-notification-template` for notifications
- **Step 11**: Use `luxehomes-endpoint-builder` for admin/auth

### Phase 4: Voice & Frontend (Steps 12-14)
- **Step 12**: Use `luxehomes-endpoint-builder` for voice WebSocket
- **Step 13-14**: Manual frontend implementation

### Phase 5: Testing & Deployment (Steps 15-16)
- **Step 15**: Use `luxehomes-flow-tester` for end-to-end testing
- **Step 16**: Manual deployment

---

## 🎯 Common Workflows

### Adding a New Feature

1. **Plan**: Describe the feature to Claude
2. **Agent**: Use `luxehomes-agent-builder` if it needs a new agent
3. **Tools**: Use `luxehomes-function-tool` for database/API operations
4. **Endpoint**: Use `luxehomes-endpoint-builder` to expose via API
5. **Test**: Use `luxehomes-flow-tester` to verify it works
6. **Notify**: Use `luxehomes-notification-template` if it needs notifications

### Debugging Issues

1. **Test**: Use `luxehomes-flow-tester` to reproduce the issue
2. **Identify**: Check which component is failing (agent, tool, endpoint, etc.)
3. **Fix**: Use the appropriate skill to fix the component
4. **Verify**: Re-run tests to confirm fix

### Extending the Database

1. **Model**: Use `luxehomes-database-model` to create/modify models
2. **Migration**: Generate and apply Alembic migration
3. **Tool**: Use `luxehomes-function-tool` to create CRUD operations
4. **Endpoint**: Use `luxehomes-endpoint-builder` to expose via API
5. **Test**: Use `luxehomes-flow-tester` to verify persistence

---

## 💡 Best Practices

### When to Use Skills

**DO use skills for:**
- Creating new components (agents, tools, endpoints)
- Following project patterns and conventions
- Complex workflows (testing, migrations, notifications)
- Learning how to implement features correctly

**DON'T use skills for:**
- Simple file edits (just ask Claude directly)
- One-off debugging (describe the issue directly)
- Reading existing code (use Read tool)

### Combining Skills

Skills work together. Common combinations:

**New Agent Feature:**
1. `luxehomes-agent-builder` → Create agent
2. `luxehomes-function-tool` → Create tools for agent
3. `luxehomes-guardrail-creator` → Add safety checks
4. `luxehomes-flow-tester` → Test the feature

**New Data Model:**
1. `luxehomes-database-model` → Create model + migration
2. `luxehomes-function-tool` → Create CRUD tools
3. `luxehomes-endpoint-builder` → Create API endpoints
4. `luxehomes-flow-tester` → Test persistence

**New Notification:**
1. `luxehomes-notification-template` → Create template
2. `luxehomes-function-tool` → Integrate into save_lead
3. `luxehomes-flow-tester` → Test delivery

---

## 🔧 Customizing Skills

Skills are markdown files in this directory. You can:

1. **Edit existing skills** - Update patterns as you learn what works
2. **Add examples** - Include real code from your project
3. **Remove sections** - Delete parts you don't need
4. **Add new skills** - Create skills for other workflows

To edit a skill:
```bash
# Open in your editor
code .claude/skills/luxehomes-agent-builder/SKILL.md
```

---

## 📖 Learning Resources

### Understanding the Blueprint

Before using skills, read these sections of `LuxeHomes_Master_Blueprint.md`:

- **Section 01**: Project overview and goals
- **Section 03**: Complete folder structure
- **Section 07**: OpenAI Agents SDK patterns
- **Section 08**: Function tools
- **Section 15**: Implementation order

### Key Concepts

**Agents SDK:**
- Agents are specialists with specific instructions
- Tools are functions agents can call
- Handoffs route conversations between agents
- Guardrails protect against off-topic/unsafe content

**Architecture:**
- Perception → Reasoning → Action
- LLM never touches database directly
- Tools are the bridge between LLM and system
- Context persists across conversation turns

**Testing:**
- Test each component in isolation first
- Then test end-to-end flows
- Always test in DRY_RUN mode first
- Verify database persistence

---

## 🆘 Troubleshooting

### Skill Not Triggering

If Claude doesn't use a skill when you expect:

1. **Be specific**: "Use luxehomes-agent-builder to create a mortgage agent"
2. **Describe the task**: Skills trigger based on task description
3. **Check skill description**: Read the "Use when" section

### Skill Output Doesn't Match Project

Skills are templates. You may need to:

1. **Adapt to your needs**: Modify generated code
2. **Update the skill**: Edit SKILL.md with your patterns
3. **Provide context**: Tell Claude about project-specific requirements

### Need Help

Ask Claude:
- "How do I use the luxehomes-agent-builder skill?"
- "Show me an example of using luxehomes-function-tool"
- "What's the difference between luxehomes-endpoint-builder and luxehomes-function-tool?"

---

## 📊 Skill Coverage

| Component | Skill | Coverage |
|-----------|-------|----------|
| Agents | luxehomes-agent-builder | ✅ Complete |
| Function Tools | luxehomes-function-tool | ✅ Complete |
| API Endpoints | luxehomes-endpoint-builder | ✅ Complete |
| Database | luxehomes-database-model | ✅ Complete |
| Guardrails | luxehomes-guardrail-creator | ✅ Complete |
| Notifications | luxehomes-notification-template | ✅ Complete |
| Testing | luxehomes-flow-tester | ✅ Complete |
| Frontend | - | ⚠️ Manual |
| Deployment | - | ⚠️ Manual |

---

## 🎓 Next Steps

1. **Read the blueprint**: Understand the full architecture
2. **Set up environment**: Follow Section 02 (uv setup)
3. **Start building**: Follow Section 15 implementation order
4. **Use skills**: Let Claude guide you with these skills
5. **Test frequently**: Use luxehomes-flow-tester after each step
6. **Deploy**: Follow Section 14 deployment guide

---

## 📝 Notes

- Skills are designed for solo development (you mentioned building alone)
- All skills respect DRY_RUN mode for safe testing
- Skills include bilingual support (Urdu + English) where relevant
- Skills follow async/await patterns throughout
- Skills use uv package manager (not pip)

---

**Built for LuxeHomes Pakistan** — Your properties sell 24/7, even while you sleep.

*Last updated: 2026-05-07*

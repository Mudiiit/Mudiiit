![Mudit Sharma · Software engineering · Backend systems and applied AI](./header.png)

I’m a computer science student at **GLA University**, graduating in **2027**. I build tools that help students decide what to learn next and when to review it. My current projects explore payment reliability and real-time collaboration.

[LinkedIn](https://www.linkedin.com/in/mudiiit/) · [Algorithm notebook](https://github.com/Mudiiit/leetcode) · LeetCode Knight

## Selected work

### [SkillBridge AI](./skillbridge/README.md) · Career planning

I led a five-person team, designed the ML pipeline and integrated Gemini. Our Python engine gives more weight to skills demonstrated in projects than to keywords in a list. A prerequisite graph orders the learning plan, and Gemini explains the results.

**98.68% micro-F1** for skill extraction on 70 held-out profiles · **52 skills** and **75 prerequisite links**

[Read the case study](./skillbridge/README.md) · [Explore the Python example](./skillbridge/roadmap.py)

### [StudySync AI](https://github.com/Mudiiit/StudySync-AI) · Spaced repetition

The scheduler adjusts review intervals based on quiz performance. In one test, a score of 45/100 brings a review forward from five days away to tomorrow.

[Scheduling logic](https://github.com/Mudiiit/StudySync-AI/blob/main/apps/api/src/planner/services/scheduler.service.ts) · [Unit tests](https://github.com/Mudiiit/StudySync-AI/blob/main/apps/api/src/planner/services/scheduler.service.spec.ts) · TypeScript, Next.js, NestJS, PostgreSQL

## In development

- **PayCore** · I’m building a wallet with a double-entry ledger and idempotency keys so clients can retry a transfer safely after a timeout.
- **CodeTogether** · I’m building a shared code editor with Monaco. One challenge is preserving local edits when someone reconnects to a room.

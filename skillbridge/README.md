# SkillBridge AI

**How do you turn a list of missing skills into a useful learning plan?**

A student knows HTML and CSS. A frontend role calls for JavaScript, React and Next.js. A checklist gives the student three gaps. The order matters because each of those tools builds on the one before it.

**My role** · I led our five-person team at GLA University. I designed the ML pipeline, researched semantic matching and integrated Gemini with the scoring and planning services. My teammates worked on résumé parsing, the backend and graph solver, the interface, and evaluation.

**Stack** · Python, FastAPI, NetworkX, Next.js, TypeScript and PostgreSQL

The application source is private. The [standalone Python example](./roadmap.py) below illustrates how to order prerequisites using only the standard library.

## Who decides the score?

Imagine two résumés. One lists Python under interests. The other describes building an API in Python. Both contain the same keyword, but the second gives us stronger evidence of how the person used it.

Our engine weighs that context when matching a profile against six target roles. Python calculates the score. Gemini uses those results to explain gaps and suggest interview practice. The score stays the same if the language model is offline.

## The decision behind the roadmap

The matching engine uses skill names, aliases and MiniLM embeddings to identify relevant experience. We kept a separate graph for prerequisites. Similarity alone cannot tell us which skill to learn first. React and Vue are closely related, but a learner does not have to study one before the other.

We curated **52 skills and 75 directed edges**. Each edge points from a prerequisite to a skill that depends on it. We check for cycles, collect the prerequisites of the target skills and use a topological ordering to place the missing ones in sequence. The graph reflects our curriculum choices. A different curriculum can use different edges.

![Example of a learner who knows HTML and CSS and needs JavaScript before React and Next.js](./path.png)

## The bug that changed the result

A skill backed by a project sometimes received the same credit as a passing mention. The problem appeared at the boundary between extraction and matching.

The parser sent a score and evidence type for each skill. Both matchers looked for the same values under different field names. When they couldn’t find them, they quietly assigned the default score for a mention. The API still returned a valid response, so a status check alone would have missed the bug.

We added aliases to the schema and updated both matchers to accept either spelling. To check the fix, we followed a project-backed skill through the API and confirmed that it still received full credit at the end.

## A simulation should leave the original alone

In one synthetic full-stack scenario, adding Node.js changed the role match from **27.5% to 42.5%** and unlocked Express.js as a next step. We checked that the original stored profile was identical before and after the simulation. Those percentages describe the weighted match score for this example.

## What we measured

Our team evaluated **skill extraction** on 70 held-out profiles across seven domains. The extractor found all 523 annotated skills and returned 14 extra matches.

| Evaluation | Precision | Recall | Micro-F1 |
| --- | ---: | ---: | ---: |
| Held-out profiles | 97.39% | 100% | **98.68%** |
| Separate standalone NLP suite | 90.08% | 99.58% | **94.59%** |

The second suite recorded 236 correct matches, 26 false positives and one missed skill. The difference makes false positives a useful next target for error analysis. Both evaluations measure how well we identify skills in text. A candidate’s ability to apply those skills needs a separate assessment.

The project’s 199 automated tests cover the backend (93), ML engine (86) and frontend (20). The AI tests mock Gemini calls. The example below has its own [nine tests](./test_roadmap.py).

## Run the example

From the profile repository root, use Python 3.10 or later.

```sh
python3 skillbridge/roadmap.py
python3 -m unittest discover -s skillbridge -v
```

The sample prints **JavaScript → React → Next.js**. Add React to the known skills and its prerequisites are treated as satisfied for this demonstration. Try adding a circular dependency to see how validation fails.

The example uses the Python standard library and a small teaching graph. The full application uses NetworkX and its own evidence rules.

[Back to the profile](../README.md)

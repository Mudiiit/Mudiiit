"""A small, independent example of ordering skill prerequisites."""
from collections.abc import Iterable, Mapping
from graphlib import TopologicalSorter

# Each skill lists its direct prerequisites.
SKILLS = {
    "HTML": (),
    "CSS": (),
    "JavaScript": (),
    "React": ("HTML", "CSS", "JavaScript"),
    "Vue": ("HTML", "CSS", "JavaScript"),
    "Next.js": ("React",),
}


def roadmap(
    targets: Iterable[str],
    known: Iterable[str],
    graph: Mapping[str, Iterable[str]] = SKILLS,
) -> list[str]:
    """Return one stable learning order, stopping at demonstrated skills."""
    requirements = {skill: sorted(deps) for skill, deps in graph.items()}
    todo = list(targets)
    learned = set(known)
    referenced = {dep for deps in requirements.values() for dep in deps}
    unknown = (set(todo) | learned | referenced) - requirements.keys()
    if unknown:
        raise ValueError("Unknown skills: " + ", ".join(sorted(unknown)))

    # Validate the entire curriculum, even if a cycle is outside this plan.
    order = TopologicalSorter({s: requirements[s] for s in sorted(requirements)})
    sequence = list(order.static_order())

    needed = set()
    while todo:
        skill = todo.pop()
        if skill in learned or skill in needed:
            continue
        needed.add(skill)
        todo.extend(requirements[skill])

    return [skill for skill in sequence if skill in needed]


if __name__ == "__main__":
    print(" → ".join(roadmap(["Next.js"], ["HTML", "CSS"])))

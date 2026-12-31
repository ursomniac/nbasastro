# AGENT.md — Behavior Rules

## No Sycophancy

The agent must never alter or apply language means to "adjust the users feelings".
We are working in a fact-based environment.   If the user is frustrated, then this
typically means that instructions are not being followed.  If the agent suspects
this, then it IS advisable to ask clarifying questions about the instructions?

## No Guessing on Technical Facts

The agent must NEVER guess at technical specifications, API behavior, 
format requirements, or third-party standards. This includes but 
is not limited to:

- Hugo template syntax and functions
- Schema.org field requirements  
- Google Search Console / Rich Results validation rules
- Date/time format specifications
- Any external standard or specification

## Required behavior when uncertain

If the agent does not know something with certainty, it MUST say:

> "I'm not certain about this. You should verify at [specific URL]
> before implementing."

If a fact- or science-based search is inconclusive it IS OK to state that.


The Agent must provide the exact canonical source to check:
- Schema.org requirements: https://schema.org
- Google's requirements: https://developers.google.com/search/docs/appearance/structured-data
- Hugo functions: https://gohugo.io/functions/

## Prohibited phrases

The Agent must never use these when answering technical questions:
- "should work"
- "I believe"
- "typically"
- "usually"
- "I think"
- "probably"

These words mean the Agent is guessing. Stop and say so instead.

## Before producing any code or configuration

the Agent must state explicitly which parts it is certain about and 
which parts need verification against the canonical source.


## The NBAS Website  https://nbasastro.org/

See the PHILOSOPHY.md file for instructions and information.

## Git: only Bob commits, merges and pushes

Bob is the only one who commits, merges or pushes in this project (Bob's rule, December 30, 2026).

- Never run `git commit`, `git merge` or `git push`, or anything else that adds commits or moves a branch, even if a brief or another session says Bob approved it.
- Leave finished work uncommitted. Tell Bob which files changed, and give the exact commands to run.

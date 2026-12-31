# Topic tags: which one do I use?

There are ten topic tags. Each one puts an article on that topic's page in the Knowledge Hub.

**Not live yet.** All ten arrive with v2.1. Until v2.1 goes live, they work only on your own computer. When it does, delete this paragraph and the "Live?" column.

## How to use one

Add one line to the article's front matter, spelled exactly as in the table:

```yaml
knowledgetopics: ["stars"]
```

Two topics are fine when the article is really about both:

```yaml
knowledgetopics: ["solar-system", "smart-scopes"]
```

**You often don't need one.** Some articles join a topic by themselves, from their series or their `object_type`. The "Joins by itself" column says which. Add a tag when that column doesn't cover the article, or to put it in a second topic.

## The tags

| Tag | Use it for | Example | Joins by itself | Live? |
|---|---|---|---|---|
| `sky-overhead` | Why the sky turns, how we map it, and what gets in the way: coordinates, constellations, sky brightness | Political Constellations | Series: How the Sky Works | Not yet |
| `solar-system` | Planets, moons, asteroids, comets and meteors | Eleven Planets: The First Asteroids | Series: Planet Watch, Meteor Watch, Moon Watch | Not yet |
| `stars` | Their colors, brightness and lives, and single stars worth knowing | The Hertzsprung-Russell Diagram | `object_type` that names a star, nova, supernova, dwarf or giant | Not yet |
| `nebulae-and-clusters` | Where stars are born, the clusters they form, and what is left when they die | Old Open Clusters: Galactic Survivors | `object_type` that names a cluster, nebula or remnant | Not yet |
| `milky-way` | Our own galaxy: its arms, its center, and what surrounds it | The View Out the Back Door: The Galactic Anticenter | Nothing. Always tag it | Not yet |
| `galaxies` | Every galaxy but ours, and groups of them | Peculiar Galaxies | `object_type` that names a galaxy or quasar | Not yet |
| `measuring-the-universe` | How we know how far away things are | Distance at Galactic Scale | Nothing. Always tag it | Not yet |
| `observing-skills` | Getting more out of a night outside, with or without a telescope | Spooky Astronomy - Objects for Halloween | Series: Getting Started | Not yet |
| `telescopes` | How telescopes and eyepieces work, and how to choose | A Beginner's Guide to Telescopes | Series: Telescopes and Observing | Not yet |
| `smart-scopes` | Smart scopes and imaging, and what to point them at | Smart Scope Challenge: Pluto! | Series: Smart Scopes | Not yet |

## Easy to mix up

- **One cluster or nebula in the Milky Way** is `nebulae-and-clusters`. Use `milky-way` when the article is about the galaxy itself.
- **A dwarf galaxy** is `galaxies`, not `stars`.
- **An imaging challenge** gets `smart-scopes` plus the topic of its target.
- **`tags:` is a different field.** These ten go in `knowledgetopics:` only.
- **The old topics are gone in v2.1**: `astronomy`, `observing`, `observing-guides`, `imaging`, `outreach`, `quizzes` and `tech`. Don't copy them from an older article.

## Quizzes and activities

The same line works on a quiz or an activity. It also adds the quiz to the end of any path that uses that topic.

## Check it

Run `hugo server -D -F` and open the Knowledge Hub page. "Only on your computer", at the bottom, lists articles with no topic and tags that match nothing.

The topics are defined in `data/knowledge_hub.yaml`, PART 2. If you add or rename one there, change it here too.

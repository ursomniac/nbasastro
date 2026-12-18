---
title: "Guess the Planet!"
byline: "Match each planet to one of its characteristics"
date: 2026-05-26
authors: ["nbas-staff"]
series: ["astronomy-quiz"]
knowledgetopics: ["quizzes"]
level: "beginner"
description: "Eight questions matching planets to their characteristics — from density to moons to rings. How well do you know our solar system?"
thumbnail: "earth.webp"
quiz:
  passing_score: 80
  scoring: "first-only"
  renderer: "choose-image"
  questions:

    - id: 1
      text: "My average density is so low, I'd float!"
      answers:
        - text: "Mercury"
          image: "mercury.webp"
          correct: false
          explanation: "Mercury is 2nd most dense planet (next to Earth).  It probably has lost most of its outer material from past collisions, and has a disproportionately large metal core."
        - text: "Earth"
          image: "earth.webp"
          correct: false
          explanation: "Although it's covered in water, Earth is the densest planet, with an iron core."
        - text: "Saturn"
          image: "saturn.webp"
          correct: true
          explanation: "Correct! Saturn's density is the lowest of all planets: only 70% that of water."
        - text: "Uranus"
          image: "uranus.webp"
          correct: false
          explanation: "Uranus has the second lowest density of all the planets, but it's still 1.2x denser than water on average."

    - id: 2
      text: "I spin upside down, and my \"day\" is longer than my year!"
      answers:
        - text: "Mercury"
          image: "mercury.webp"
          correct: false
          explanation: "Mercury has the 2nd slowest rotation: 58.6 days, and almost no axial tilt ~0.03° which means no seasons!"
        - text: "Venus"
          image: "venus.webp"
          correct: true
          explanation: "Venus has a retrograde rotation - the axial tilt is 177° so basically it's upside down.  It has the longest \"day\" (243 Earth days) which is longer than the time it takes to go around the Sun (only 225 days)."
        - text: "Jupiter"
          image: "jupiter.webp"
          correct: false
          explanation: "Jupiter has the fastest rotation: it's average \"day\" is just under 10 hours.  It also has a very small 3° axial tilt."
        - text: "Neptune"
          image: "neptune.webp"
          correct: false
          explanation: "At the equator, Neptune takes 16.11 hours to complete a rotation, and an axial tilt of 28.3°, slightly larger than the Earth."

    - id: 3
      text: "I have the tallest mountain and largest range of elevation of any planet."
      answers:
        - text: "Earth"
          image: "earth.webp"
          correct: false
          explanation: "While Mt. Everest is the tallest mountain (5.5 miles), and the Mariana Trench reaches 6.8 miles below sea level, that 15.3 mile range is small compared to Mars!"
        - text: "Mercury"
          image: "mercury.webp"
          correct: false
          explanation: "Of the terrestrial planets, Mercury has the lowest range in elevation: only 6.2 miles between Rachmaninoff Basin and the equatorial highlands."
        - text: "Mars"
          image: "mars.webp"
          correct: true
          explanation: "Correct! Even though it's smaller than Earth or Venus, the range from it's lowest point (Hellas Planitia) to the top of Olympus Mons, is a whopping 18.3 miles!"
        - text: "Venus"
          image: "venus.webp"
          correct: false
          explanation: "Venus only has a range of 8.6 miles from Diana Chasma as its lowest point, to Maxwell Montes as its highest peak."

    - id: 4
      text: "I was once listed as a star on a star atlas!"
      answers:
        - text: "Pluto"
          image: "pluto.webp"
          correct: false
          explanation: "Pluto was discovered by photography in 1930.  It would have been too faint to have shown up on any of the star atlased printed before then."
        - text: "Neptune"
          image: "neptune.webp"
          correct: false
          explanation: "Neptune was discovered in 1846; its existence was suspected because of perturbations in the orbit of Uranus.  It appears that Galileo might have seen it in 1613, mistaking it for a star while making observations of Jupiter and its moons, but that wasn't a star atlas"
        - text: "Venus"
          image: "venus.webp"
          correct: false
          explanation: "Venus was mistaken for flying aircraft a few times in WWII, but no one has ever made the mistake of thinking it was a star when drafting a star atlas."
        - text: "Uranus"
          image: "uranus.webp"
          correct: true
          explanation: "Correct! In observations from 1690 John Flamsteed noted the star 34 Tauri not realizing it was a star, and it was presented in his Atlas Coelestis, published in 1729.  Coincidentally, Uranus will pass this point in its orbit in 2026!"

    - id: 5
      text: "If you stand in the right place at the right time, you can see \"double\" sunrises and sunsets."
      answers:
        - text: "Mercury"
          image: "mercury.webp"
          correct: true
          explanation: "Correct!  Because Mercury's orbit is elliptical, when it's closest to the Sun, it's moving faster in its orbit than it is rotating.  So, you could see the Sun rise, then go back down below the horizon and then rise again. (The whole event takes 16 Earth days though.)"
        - text: "Earth"
          image: "earth.webp"
          correct: false
          explanation: "Although close to the poles you get to see 24h daylight or darkness at different times of the year, there's no way to make a \"double sunrise\"."
        - text: "Venus"
          image: "venus.webp"
          correct: false
          explanation: "Venus rotates slowly - so slowly that if you were standing on Venus (and there were no clouds), the Sun would rise in the West and set in the East, but there are no \"double\" sunrises."
        - text: "Pluto"
          image: "pluto.webp"
          correct: false
          explanation: "Pluto has a longer rotation than most planets or dwarf planets, but it moves around the Sun so slowly that the effect of a \"double\" sunrise could never happen."

    - id: 6
      text: "The winds in my atmosphere are the strongest and fastest "
      answers:
        - text: "Jupiter"
          image: "jupiter.webp"
          correct: false
          explanation: "Although Jupiter is the largest planet and has the most rapid rotation, the strongest winds in the belts are only 900 mph."
        - text: "Neptune"
          image: "neptune.webp"
          correct: true
          explanation: "Correct! Winds on Neptune can exceed 1,200 mph, faster than sound."
        - text: "Saturn"
          image: "saturn.webp"
          correct: false
          explanation: "Close!  Saturn has the 2nd fastest wind speeds, as high as 1,100 mph, but don't reach the level of Neptune."
        - text: "Earth"
          image: "earth.webp"
          correct: false
          explanation: "While the wind speed record is 321 mph in a tornado, that's puny compared to the wind speeds seen in the gas giant planets (because there's no \"ground\" slowing them down with friction."

    - id: 7
      text: "Most of my surface is the youngest."
      answers:
        - text: "Pluto"
          image: "pluto.webp"
          correct: false
          explanation: "While parts of Pluto's Tombaugh Regio are young (maybe only 10 million years old), the rest of the surface is ancient (billions of years old) "
        - text: "Earth"
          image: "earth.webp"
          correct: true
          explanation: "Correct! Earth is the only planet with active plate tectonics: the oceanic crust is only about 200 million years old on average (recent by geologic standards.  But across all the objects in the solar system, Jupiter's moon Io has so much volcanic activity, its surface is being replenished in a fraction of this time."
        - text: "Venus"
          image: "venus.webp"
          correct: false
          explanation: "Venus had a catastrophic event about 500 million years ago that completely resurfaced the planet, but it has no active plate tectonics. "
        - text: "Mars"
          image: "mars.webp"
          correct: false
          explanation: " Mars has had volcanic activity and has several huge ancient volcanoes, but its surface is ancient: billions of years old."

    - id: 8
      text: "My storms last the longest."
      answers:
        - text: "Saturn"
          image: "saturn.webp"
          correct: false
          explanation: "Saturn occasionally shows \"white ovals\" that can last for about six months, sometime a few at the same time.  At the poles is the hexagon-shaped feature, but that's a semi-permanent jet stream patterns surrounding a vortex and not a storm itself."
        - text: "Earth"
          image: "earth.webp"
          correct: false
          explanation: "The most powerful storms only last weeks."
        - text: "Mars"
          image: "mars.webp"
          correct: false
          explanation: "The dust storms on Mars can last months, and almost cover the entire planet.  One dust storm led to the sad demise of the Opportunity Rover."
        - text: "Jupiter"
          image: "jupiter.webp"
          correct: true
          explanation: "Correct!  Observations of Jupiter show storms like the Great Red Spot that have endured for centuries.  However, while there observations of a spot in the 17th century, there are no mentions of it again until the 19th century (and people obviously looked at Jupiter with telescopes in the interim).  So it's possible that it went away and came back or, we've observed two different storms!  Either way though, the Great Red Spot has been around for well over 150 years."

---
{{< quiz >}}

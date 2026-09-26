"""The machine's brain — a 100% offline content bank.

This is why the machine needs NO AI APIs: every topic below is a
ready-to-say script. The scheduler picks one per day (never repeating
until the whole bank is used), the voice reads it, the renderer makes
it pretty. Swap the niche by swapping this file — nothing else changes.
"""
from __future__ import annotations

BANK = [
    {
        "id": "honey-never-spoils",
        "title": "Honey Never Spoils",
        "scenes": [
            "Archaeologists opened 3,000-year-old honey jars in Egypt.",
            "The honey was still perfectly edible.",
            "Its chemistry is so hostile to bacteria, it simply cannot rot.",
            "Sealed honey outlives empires.",
            "The jar in your kitchen could outlive your great-grandkids.",
        ],
    },
    {
        "id": "octopus-three-hearts",
        "title": "Octopuses Have 3 Hearts",
        "scenes": [
            "An octopus pumps blood with three separate hearts.",
            "Two hearts push blood through the gills.",
            "The third one serves the rest of the body.",
            "When it swims, the main heart stops beating.",
            "That's why octopuses prefer crawling over swimming.",
        ],
    },
    {
        "id": "bananas-are-berries",
        "title": "Bananas Are Berries. Strawberries Aren't.",
        "scenes": [
            "Botanically, a banana is a berry.",
            "So are eggplants, kiwis, and pumpkins.",
            "Strawberries? Not berries at all.",
            "Their seeds sit on the OUTSIDE, which disqualifies them.",
            "Botany has been trolling your fruit bowl your whole life.",
        ],
    },
    {
        "id": "venus-day-longer-than-year",
        "title": "A Day on Venus Is Longer Than Its Year",
        "scenes": [
            "Venus spins so slowly, one full day-night cycle takes 117 Earth days.",
            "But it orbits the sun in only 225 Earth days.",
            "Its day is more than half of its year.",
            "Also, it spins backwards.",
            "On Venus, the sun rises in the west.",
        ],
    },
    {
        "id": "sharks-older-than-trees",
        "title": "Sharks Are Older Than Trees",
        "scenes": [
            "Sharks have existed for about 450 million years.",
            "The first trees appeared roughly 350 million years ago.",
            "Sharks predate trees by 100 million years.",
            "They also predate Saturn's rings.",
            "Sharks were already ancient before dinosaurs existed.",
        ],
    },
    {
        "id": "tardigrades-survive-space",
        "title": "These Animals Survive Outer Space",
        "scenes": [
            "Tardigrades are smaller than a grain of salt.",
            "They can survive freezing, boiling, and radiation.",
            "In 2007, scientists sent them into open space.",
            "They came back alive.",
            "Some were even still laying eggs.",
        ],
    },
    {
        "id": "sloths-breath",
        "title": "Sloths Can Hold Their Breath 40 Minutes",
        "scenes": [
            "Sloths can slow their heart rate by up to 90 percent.",
            "That lets them hold their breath for around 40 minutes.",
            "Dolphins manage about 10.",
            "Seals reach around 20.",
            "The slowest animal on land is a diving champion.",
        ],
    },
    {
        "id": "lightning-hotter-than-sun",
        "title": "Lightning Is 5x Hotter Than the Sun",
        "scenes": [
            "A lightning bolt reaches about 30,000 Kelvin.",
            "The surface of the sun is around 5,500 Kelvin.",
            "That makes lightning roughly five times hotter.",
            "All of that happens in a channel thinner than your thumb.",
            "For a split second, the sky out-shines the sun.",
        ],
    },
    {
        "id": "we-are-star-stuff",
        "title": "You Are Made of Dead Stars",
        "scenes": [
            "Nearly every atom in your body was forged inside a star.",
            "Carbon, oxygen, iron — all cooked in stellar cores.",
            "When those stars exploded, they scattered the ingredients.",
            "Billions of years later, some of it became you.",
            "You are the universe, looking at itself.",
        ],
    },
    {
        "id": "antarctica-desert",
        "title": "Antarctica Is a Desert",
        "scenes": [
            "A desert is defined by precipitation, not heat.",
            "Antarctica's interior gets under 50 millimeters per year.",
            "That's drier than the Sahara in places.",
            "It's the largest desert on the planet.",
            "A frozen desert, but a desert nonetheless.",
        ],
    },
    {
        "id": "brain-no-pain",
        "title": "Your Brain Feels No Pain",
        "scenes": [
            "The brain has no pain receptors.",
            "That's why brain surgery can happen while you're awake.",
            "Patients can talk to surgeons during the operation.",
            "Headaches come from nerves and tissue around the brain.",
            "The organ that thinks about pain can't feel it.",
        ],
    },
    {
        "id": "stomach-lining",
        "title": "You Get a New Stomach Lining Every Few Days",
        "scenes": [
            "Stomach acid is strong enough to dissolve metal.",
            "To survive it, your stomach replaces its lining every 3 to 5 days.",
            "You essentially digest yourself, and rebuild yourself.",
            "All day. Every day. Silently.",
            "Your body is a non-stop renovation project.",
        ],
    },
    {
        "id": "blue-whale-heart",
        "title": "A Blue Whale's Heart Is the Size of a Car",
        "scenes": [
            "A blue whale's heart weighs around 180 kilograms.",
            "It's roughly the size of a small golf cart.",
            "Its heartbeat can slow to 2 beats per minute on deep dives.",
            "You could hear it from 3 kilometers away underwater.",
            "The largest heart in the animal kingdom.",
        ],
    },
    {
        "id": "more-trees-than-stars",
        "title": "More Trees Than Stars in the Milky Way",
        "scenes": [
            "Earth holds roughly 3 trillion trees.",
            "The Milky Way holds 100 to 400 billion stars.",
            "That's about 10 trees for every star in our galaxy.",
            "Look at the night sky, then look at a forest.",
            "The forest wins. By a factor of ten.",
        ],
    },
    {
        "id": "mercury-day",
        "title": "One Day on Mercury = Two Mercury Years",
        "scenes": [
            "Mercury rotates painfully slowly on its axis.",
            "One solar day there takes 176 Earth days.",
            "But it circles the sun in just 88 Earth days.",
            "So a single day on Mercury spans two full years.",
            "Your birthday would come twice a day.",
        ],
    },
    {
        "id": "pineapple-eats-back",
        "title": "Pineapples Eat You Back",
        "scenes": [
            "Pineapples contain an enzyme called bromelain.",
            "It breaks down proteins — including yours.",
            "That's why your tongue tingles after eating pineapple.",
            "The fruit is quietly digesting you while you eat it.",
            "Every bite is a two-way battle.",
        ],
    },
    {
        "id": "wombat-cube-poop",
        "title": "Wombats Poop Cubes",
        "scenes": [
            "Wombats produce cube-shaped droppings.",
            "Roughly 80 to 100 cubes per night.",
            "The cubes form in their unusually elastic intestines.",
            "Cubes don't roll away, so they mark territory better.",
            "Wombats basically invented 3D printing for poop.",
        ],
    },
    {
        "id": "scorpions-glow",
        "title": "Scorpions Glow Under UV Light",
        "scenes": [
            "Shine a UV light on a scorpion and it glows blue.",
            "Their exoskeleton contains fluorescent chemicals.",
            "Scientists still aren't fully sure why.",
            "One theory: it helps them detect light in the dark.",
            "They may use their whole body as an eye.",
        ],
    },
    {
        "id": "hippo-sunscreen",
        "title": "Hippos Sweat Their Own Sunscreen",
        "scenes": [
            "Hippo sweat starts clear, then turns orange-red.",
            "It contains natural sunscreen and antibiotics.",
            "The red pigment blocks ultraviolet light.",
            "In the blazing African sun, they never burn.",
            "Their sweat is literally medicine.",
        ],
    },
    {
        "id": "immortal-jellyfish",
        "title": "This Jellyfish Can't Die of Old Age",
        "scenes": [
            "Turritopsis dohrnii is called the immortal jellyfish.",
            "When injured or aging, it reverses its life cycle.",
            "It turns back into a baby polyp and starts over.",
            "Potentially forever.",
            "Biologically, it can cycle through life with no limit.",
        ],
    },
    {
        "id": "moonquakes",
        "title": "The Moon Has Earthquakes",
        "scenes": [
            "They're called moonquakes, and they're real.",
            "Apollo astronauts left seismometers on the surface.",
            "The moon rings like a bell when struck.",
            "Some quakes are triggered by Earth's gravity pulling on it.",
            "The quiet sky is shaking more than you think.",
        ],
    },
    {
        "id": "neutron-star-sugar",
        "title": "A Sugar-Cube of This Star Weighs a Billion Tons",
        "scenes": [
            "Neutron stars are collapsed cores of dead suns.",
            "Their matter is crushed unimaginably dense.",
            "One teaspoon would weigh about a billion tons.",
            "That's a mountain, compressed into a sugar cube.",
            "All spinning hundreds of times per second.",
        ],
    },
    {
        "id": "blink-math",
        "title": "You Spend 10% of Waking Life Blinking",
        "scenes": [
            "You blink around 15 to 20 times per minute.",
            "Each blink is a third of a second.",
            "Add it up and your eyes are closed for hours a day.",
            "Your brain edits the gaps out, so you never notice.",
            "You're watching a movie with 10 percent of the frames missing.",
        ],
    },
    {
        "id": "elephants-jump",
        "title": "Elephants Are the Only Mammal That Can't Jump",
        "scenes": [
            "Elephants physically cannot jump.",
            "Their leg bones and ankles are built for weight, not spring.",
            "All four feet never leave the ground at once.",
            "Even baby elephants can only hop with two feet.",
            "The largest land animal gave up jumping entirely.",
        ],
    },
    {
        "id": "potato-space",
        "title": "The First Vegetable Grown in Space Was a Potato",
        "scenes": [
            "In 1995, NASA grew potatoes aboard the space shuttle Columbia.",
            "It was the first food ever cultivated in orbit.",
            "Not lettuce, not tomatoes — potatoes.",
            "The same crop that feeds Earth's harshest places.",
            "Space farming started with french fry material.",
        ],
    },
    {
        "id": "spain-anthem",
        "title": "Spain's National Anthem Has No Words",
        "scenes": [
            "Spain's anthem, the Marcha Real, has no official lyrics.",
            "It's one of only a few wordless national anthems on Earth.",
            "Fans at matches hum along instead of singing.",
            "Multiple attempts to add words have failed.",
            "An entire nation, in instrumental mode.",
        ],
    },
    {
        "id": "coffee-cherry",
        "title": "Coffee Beans Grow Inside a Fruit",
        "scenes": [
            "Coffee comes from a cherry-like red fruit.",
            "Each fruit holds two seeds — the beans.",
            "The fruit itself is sweet and edible.",
            "It tastes nothing like coffee.",
            "Your morning brew is roasted fruit seeds.",
        ],
    },
    {
        "id": "cold-hot-water",
        "title": "Hot Water Can Freeze Faster Than Cold",
        "scenes": [
            "It sounds impossible, but it's observed in labs.",
            "It's called the Mpemba effect.",
            "Under certain conditions, hot water freezes first.",
            "A Tanzanian student proved it in 1963 after teachers mocked him.",
            "Physicists still argue about why it works.",
        ],
    },
    {
        "id": "russia-timezones",
        "title": "Russia Has 11 Time Zones",
        "scenes": [
            "Russia spans 11 time zones.",
            "When Vladivostok eats dinner, Kalininggrad is at breakfast.",
            "France, with its territories, technically has 12.",
            "But Russia's zones are contiguous land.",
            "One country, one morning, eleven different clocks.",
        ],
    },
    {
        "id": "eiffel-tower-grows",
        "title": "The Eiffel Tower Grows Every Summer",
        "scenes": [
            "Heat makes iron expand.",
            "In summer, the Eiffel tower grows up to 15 centimeters taller.",
            "It also leans slightly away from the sun.",
            "The side facing the sun expands more.",
            "A 10,000-ton monument that breathes with the seasons.",
        ],
    },
    {
        "id": "blood-vessels-distance",
        "title": "Your Blood Vessels Could Wrap the Earth Twice",
        "scenes": [
            "An adult has about 100,000 kilometers of blood vessels.",
            "That's enough to circle the Earth 2.5 times.",
            "Most of that length comes from tiny capillaries.",
            "All of it fits inside your body.",
            "You're carrying a planet-sized transportation network.",
        ],
    },
    {
        "id": "cats-sounds",
        "title": "Cats Only Meow at Humans",
        "scenes": [
            "Adult cats rarely meow at each other.",
            "Meowing is a language they developed for people.",
            "Each cat customizes its meow for its owner.",
            "They basically train us with a private vocabulary.",
            "Your cat has a voice it uses for you alone.",
        ],
    },
]

assert len(BANK) >= 30, "content bank too small — need at least 30 topics"

"""Writes index.html from the list of films below."""

from html import escape
from pathlib import Path

FILMS = [
    ("boston-tea-party", "The Night Boston Dumped 92,000 Pounds of Tea", "They broke open 342 chests of tea, and then somebody replaced a broken padlock.",
     "Samuel Adams by John Singleton Copley; Boston Tea Party by Nathaniel Currier"),
    ("tutankhamun", "The Candle in Tutankhamun's Tomb", "He had one season left and no money. Then a boy tripped on a stone step.",
     "Photographs from the tomb excavation by Harry Burton"),
    ("vasa", "The Vasa: Sunk in 1,300 Metres", "Everyone knew the ship would tip over. Nobody dared to tell the king.",
     "Vasa, 14 May 1961, press photo"),
    ("titanic", "The Secret Behind Finding the Titanic", "Everyone thought he was looking for the Titanic. He was on a mission for the Navy.",
     "Titanic wreck bow, courtesy of NOAA / Institute for Exploration"),
    ("goodyear", "The Man Who Dropped Rubber On A Stove", "He was jailed for debt, he sold his children's schoolbooks, and he never gave up on rubber.",
     "Charles Goodyear by Southworth & Hawes"),
    ("rosetta-stone", "The Stone That Made Egypt Speak", "Nobody had read this writing for 1,400 years. He'd promised that he would when he was a boy.",
     "Jean-François Champollion by Léon Cogniet; Rosetta Stone, International Congress of Orientalists, 1874"),
]
HERO = ("mandela", "Mandela's Number Six", "They locked him up for 27 years. Then he put on their shirt.",
        "Young Mandela; President Bill Clinton with Nelson Mandela by Robert McNeely, White House")
SITE = "https://taleframe-studio.github.io/"
CHANNEL = "https://www.youtube.com/@TinyHistoryTown"


def video(key: str, title: str) -> str:
    return (f'<video controls playsinline preload="none" poster="posters/{key}.jpg" '
            f'src="videos/{key}.mp4" aria-label="{escape(title)}"></video>')


films = "\n".join(
    f"<article>{video(k, t)}<h3>{escape(t)}</h3><p class=\"muted\">{escape(line)}</p></article>" for k, t, line, _ in FILMS
)
credits = "\n".join(f"<li>{escape(t)}: {escape(c)}. Public domain.</li>" for _, t, _, c in [HERO, *FILMS])

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Taleframe: short history films from a written story</title>
<meta name="description" content="Taleframe turns a written story into a narrated 3D cartoon film for phones. Watch seven finished films.">
<meta property="og:title" content="Taleframe">
<meta property="og:description" content="A written story in, a narrated 3D cartoon history film out.">
<meta property="og:image" content="{SITE}posters/mandela.jpg">
<meta property="og:url" content="{SITE}">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
<header><strong>Taleframe</strong><a href="{CHANNEL}">Tiny History Town on YouTube</a></header>
<main>
<div class="hero">
<div>
<h1>Write the story. <em>Watch it happen.</em></h1>
<p>Taleframe is a studio that turns a written script into a narrated 3D cartoon film, sized for a phone screen.</p>
<a class="button" href="#films">Watch the films</a>
</div>
<figure>{video(HERO[0], HERO[1])}<figcaption>{escape(HERO[1])}. {escape(HERO[2])}</figcaption></figure>
</div>
<section id="films">
<h2>Six more films it made</h2>
<p class="muted">Each one is a true story, about two and a half minutes long, with sound.</p>
<div class="films">
{films}
</div>
</section>
<section>
<h2>One shot, as written and as drawn</h2>
<p class="muted">You choose the place, the time of day, the camera, the people and what they are doing. The studio draws it straight away, so you can fix a shot before any voice is recorded.</p>
<div class="pair">
<figure><img src="img/shot-form.jpg" width="822" height="558" alt="The shot editor: a line of narration, with menus for place, time, camera, people, objects and effects" loading="lazy"><figcaption>A shot from Tutankhamun's tomb in the editor</figcaption></figure>
<figure><img src="img/shot-drawn.jpg" width="360" height="640" alt="The same shot drawn: Howard Carter digging in the desert" loading="lazy"><figcaption>The live preview beside it</figcaption></figure>
</div>
</section>
<section>
<h2>How it is built</h2>
<dl>
<dt>Drawing engine</dt><dd>TypeScript and three.js. It has 44 places, 78 objects and 42 actions, and it stages the people, camera and light for every shot.</dd>
<dt>Server</dt><dd>Python. It checks the script, records the narrator, mixes the sound and renders the finished film.</dd>
<dt>Studio</dt><dd>React. This is where a script is written, edited shot by shot, previewed and scheduled.</dd>
</dl>
</section>
<section>
<h2>See more</h2>
<p>New films go up every day on <a href="{CHANNEL}">Tiny History Town</a>.</p>
<details><summary>Picture credits</summary><ul>
{credits}
</ul><p>All from Wikimedia Commons, cropped.</p></details>
</section>
</main>
<footer class="muted">The studio runs privately. This page shows what it makes.</footer>
</div>
<script>
// only one film plays at a time
document.addEventListener('play', (e) => {{
  for (const v of document.querySelectorAll('video')) if (v !== e.target) v.pause();
}}, true);
</script>
</body>
</html>
"""
Path(__file__).with_name("index.html").write_text(PAGE, encoding="utf-8")

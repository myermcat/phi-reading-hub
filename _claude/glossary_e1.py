# -*- coding: utf-8 -*-
"""Exam 1 on one A4 side: weeks 2 and 3, the map folded into the terms.

Rows are (term, who, body) for an entry, (title, note, [(k, v)]) for a small
table of terms understood against each other, and ("", "", text) for prose.
"""

GROUPS = [

("gen", "Words that turn up everywhere", [
 ("ad hoc", "her verdict on science",
  "put together for the one case in hand, with no general rule behind it. Science is ad hoc, disunified and works anyway. Wittgenstein's games: solitaire has no competition, snakes and ladders no skill, ring-a-ring-a-roses no winner. No one feature is in every game, only overlaps, which he calls a <b>family resemblance</b>. So there is no scientific method, singular."),
 ("contingent", "",
  "it could have been otherwise, and nothing made it necessary. <b>Contingently real</b>: genuinely real and could still have been built differently."),
 ("epistemology", "",
  "a view about what counts as knowledge and how you are allowed to get it. <b>Metaphysics</b> is the study of what exists and what things fundamentally are."),
 ("dualism", "",
  "a split of one thing into two. Schadewaldt's complaint: modern thought split nature from spirit, thought from extension, subject from object, where the Greeks held them together."),
 ("induction", "",
  "reasoning up from the cases you have seen to a law covering all of them. No number of cases makes the law certain, which is why it is the weak joint in foundationalism."),
 ("foundationalism", "",
  "every claim rests on a claim below it, down to a bottom layer that needs nothing under it. The kettle boils at 100 because water does, because every measurement came out that way, and there the chain stops. The bottom layer is laid by induction, so it is the least secure part."),
]),

("gk", "The Greeks", [
 ("Plato", "428 to 348 BCE", [
  ("the Forms", "perfect originals in a realm outside this one. Everything visible is a copy, so the senses show shadows"),
  ("the cave", "prisoners chained facing a wall take the shadows for the real things. Out of the <b>sensible</b> (what the senses reach) up to the <b>intelligible</b> (what only thought reaches), which he calls the journey of the soul. Being freed is painful and has to be compelled. The returner is laughed at, and whoever unchains the others would be killed. <i>Republic</i>, book seven"),
  ("dialectic", "question and answer until opinion has been sorted out from knowledge"),
  ("education", "turning the soul around to face the light. The eyes work, and they point the wrong way"),
  ("Kalliopolis", "the beautiful city, run by philosopher kings, who are awake while everyone else dreams"),
  ("the dialogues", "twenty-six, and he never speaks in his own voice. Socrates was a real person and the Socrates in them is Plato's, so no line is quotable as Plato's opinion"),
 ]),
 ("Aristotle", "384 to 322 BCE", [
  ("form", "in the thing, and not in a separate realm. Born in Stagira, never an Athenian citizen, studied under Plato, tutored Alexander"),
  ("telos", "the end a thing grows toward. An acorn heads for oak"),
  ("why it matters", "because form is here, you can cut animals open and learn something. The first biologist"),
  ("geocentrism", "falls out of telos. Earth's natural place is the centre, which is why a rock falls, so the earth sits at the centre too. Patient observation confirmed it daily for two thousand years"),
  ("attacked by", "Bacon over telos, Copernicus over the cosmos, Kuhn as the contrast for foundationalism, since telos pulls from ahead and a foundation pushes from below"),
 ]),
 ("the Greek words", "Schadewaldt", [
  ("physis", "nature, meaning the source everything grows out of"),
  ("techne", "skill at making or doing something"),
  ("episteme", "knowledge of what never changes"),
  ("empeiria", "plain experience: you can do the thing and cannot say why it works"),
  ("atechnia", "making something confidently out of a false idea of how it works"),
 ]),
 ("Homer", "eighth century BCE",
  "the earliest writer the course reaches back to. The <i>Odyssey</i> assumes a cosmos with an order and a place for everything in it, which is the ground everybody later argues on."),
 ("Heraclitus", "sixth century BCE",
  "nature is in harmony. Man's highest aptitude is saying what is and fashioning creatively by hearkening to nature. Hearkening means listening, so there is an order out there to listen to."),
]),

("md", "The break with the Greek picture", [
 ("the Middle Ages", "read by Lynn White", [
  ("the claim", "religious worldviews decide which technologies get built, written against the view that economic need drives technology"),
  ("the picture", "God is an architect, man is made in his image and told to rule the world"),
  ("the clock", "Christian history runs one way toward a goal where other religions had it circling, so there is no time to lose and manual work becomes worship"),
  ("deism, by 1300", "God as a clockmaker who set the world going and stepped back, so studying the mechanism is pious"),
 ]),
 ("Copernicus", "1473 to 1543",
  "the sun stands still and the earth moves around it. <b>Her framing:</b> he put the sun at the centre so that circular motion would still work, keeping an old Greek commitment, with no new data behind it. Against Aristotle's cosmos, which was also the Church's."),
 ("Bacon", "1561 to 1626", [
  ("empiricism", "the senses are where knowledge starts, and you make nature answer, by experiment"),
  ("knowledge is power", "know how a thing works and you can make it do what you want, offered as a promise about nature"),
  ("ant, spider, bee", "the ant is the alchemists, piling up and doing nothing. The spider is the Aristotelians, spinning systems out of themselves. The bee gathers and then digests"),
  ("against telos", "if a thing carries its purpose you wait to receive it, and he wants you to go and take it"),
 ]),
 ("Rousseau", "1712 to 1778",
  "has progress in the sciences and arts made people better? No. Learning advanced and morals did not. A society is measured by the virtue of its people, so great learning with no virtue is still barbarous, and virtue comes from education on the Greek model."),
]),

("po", "Positivism, and Kuhn against it", [
 ("positivism", "Comte, the Vienna Circle", [
  ("the doctrine", "only what can be observed and measured counts as knowledge"),
  ("non-contextual", "the result cannot depend on who ran it, or where, or when"),
  ("standardised", "anyone following the same procedure gets the same result"),
  ("analytic", "isolate one variable and hold the rest still"),
  ("Comte's three states", "explanation passes through theological, then metaphysical, then positive"),
  ("the Vienna Circle", "1920s and 1930s. A statement means something only if it can be checked against experience"),
 ]),
 ("Kuhn", "1922 to 1996", [
  ("the answer", "science does not accumulate steadily. Long stable stretches, broken by revisionary breaks"),
  ("paradigm", "the shared picture a field works from, with its instruments, standards and assumptions. Newton, Lavoisier, Mendel. His later and more careful word is <b>disciplinary matrix</b>"),
  ("normal science", "solving puzzles where the final picture is already agreed and every piece placed leads toward it"),
  ("anomaly", "a result the field cannot make fit, however hard it tries"),
  ("revolution", "the shared picture gets replaced and the anomaly is finally explained"),
  ("incommensurability", "no shared unit for measuring two paradigms against each other. Mass is fixed in Newton and changes with velocity in Einstein, so mass is conserved is true in one and false in the other. Three reasons: the meanings of terms change, indoctrination, historical context changes. Counter-example: particle detectors survived a theory change unchanged"),
  ("Whig history", "telling the past as a line of steps leading up to us. He rejects it. A revolution builds and destroys at once"),
 ]),
 ("realism", "",
  "there is one way the world is, and we can find it out and describe it accurately. <b>Instrumentalism:</b> a theory is a tool that works, with no claim attached about what is really there."),
]),

("fo", "Bentham and Foucault", [
 ("Bentham", "1748 to 1832", [
  ("utilitarianism", "the right action is whichever produces the greatest happiness for the greatest number. What he was famous for in his lifetime"),
  ("the panopticon", "a ring of cells round a central tower, two windows per cell so the occupant shows as a silhouette. The inmate is always visible and can never check whether anyone is watching"),
  ("his three words", "visibility, unverifiability, and external power becoming non-corporeal"),
  ("worth knowing", "lifelong prison reform. It was his humane replacement for hanging and filthy gaols, and was never built in Britain"),
 ]),
 ("Foucault", "1926 to 1984", [
  ("History of Madness", "1961. Psychiatry's claimed neutrality covers for controlling people who break social rules. Homosexuality, hysteria"),
  ("Discipline and Punish", "1975, and a <b>genealogy</b>: how a practice came to be, without assuming it was an improvement"),
  ("three techniques", "hierarchical observation, normalizing judgment, the examination. Watch, rank, record"),
  ("normalization", "a norm gets set and everyone is measured against it, so people sort into normal and abnormal. Her examples: standardized education, medical practice, industrial production"),
  ("power-knowledge", "knowing someone and controlling them turn out to be a single act. Bacon's equation kept, the power now over people, the verdict reversed to an accusation"),
  ("docile bodies", "bodies broken into segments, analysed, recomposed for effect, made useful and easier to control"),
  ("the plague town", "how <i>Panopticism</i> opens. The plague is met with Order"),
 ]),
]),

("sc", "Social construction, and who turns up twice", [
 ("social construction", "Sismondo, Hacking 1999", [
  ("the claim", "facts, theories and technologies get built by people, and are not simply found lying there"),
  ("Hacking", "any theory is not the only one that could have been established, so its success is no evidence for it"),
  ("how a thing is real", "enough people act as though it exists, so it cannot be wished away. Politeness has no law and no building and constrains everybody"),
  ("the test", "causal power. Gender is real because treating people as gendered produces gendered people"),
  ("kinds", "categories like gold, planet, ADHD. <b>Realist:</b> the world comes divided and we find the lines. <b>Nominalist:</b> we draw them, so they live in our language. Test case ADHD"),
 ]),
 ("Bacon, three times", "",
  "<b>Week 2</b> the founder: empiricism, experiment, knowledge is power as a promise. <b>Week 3</b> inside Foucault: the same three words become power-knowledge, power over people, the verdict reversed. <b>Week 4</b> a failed prediction: he expected method to level intellectual ability, and ten per cent of authors produce half of all papers."),
 ("Plato, twice", "",
  "<b>Week 2</b> the cave, and education as turning around. <b>Week 3</b> beside Foucault, because the panoptic utopia is meant to recall the <i>Republic</i> and the Kalliopolis. One ordered city described twice, once admiringly and once as a warning."),
]),

]

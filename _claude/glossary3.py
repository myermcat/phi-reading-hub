# -*- coding: utf-8 -*-
"""The final cheat sheet, one A4 side.

Two kinds of row.
  (term, who, "body")            one entry, keyed on the thing, opening with what it is
  (title, note, [(k, v), ...])   a small table, for terms that are only understood against
                                 each other, such as the three stances

Loose entries are alphabetical inside a block. A table sits where its subject belongs,
because the whole reason it is a table is that the rows are read together.
"""

GROUPS = [

("w8a", "Week 8 · disability", [
 ("impairment, two answers", "the disagreement", [
  ("British social model", "the body itself, a fact with no judgment attached. <b>Disability</b> is what society does with it. Built on the sex/gender parallel"),
  ("Tremain", "both an <b>effect of</b> and a <b>mechanism of</b> the apparatus of disability. Nothing in a body announces itself as a defect; a norm has to be applied"),
 ]),
 ("biosocial science, two versions", "Roberts", [
  ("the old", "biological differences produce social inequality, so you intervene on bodies"),
  ("the new", "inequality produces the biological differences, so no untouched biology is left to study"),
 ]),
 ("ableist exceptionism", "Tremain's coinage",
  "holding that language constructs social reality, then carving out disability as the one real natural fact."),
 ("accommodation", "the university policy",
  "disclose, document, adjust case by case. Objection: the burden sits on the person and the arrangement stays as it was."),
 ("disability, as she has it", "Tremain",
  "a <b>position somebody is put in</b> by an apparatus. Saying a person <i>has</i> a disability hides that."),
 ("epistemology of domination", "hers, against Mills",
  "organised not-knowing <b>maintained by people who benefit from it</b>. Mills's <i>ignorance</i> makes it sound merely not yet known."),
 ("hermeneutical injustice", "Fricker",
  "being harmed by having no name for what is happening to you. Tremain's objection: Fricker calls the unnamed postpartum depression an injustice and the unnamed social-behaviour condition <b>circumstantial bad luck</b>."),
 ("Phineas Gage", "1848",
  "the rod through the head. The contemporary record does <b>not</b> support the personality change. Told in class to prove the self is the brain."),
 ("the resume study", "Rutgers and Syracuse",
  "identical applications for accounting jobs. Disabled applicants drew about <b>26% fewer</b> expressions of interest."),
 ("type/token error", "",
  "proving something against one member of a family and claiming it against the family. <i>The social model</i> names both the family of non-medical accounts and the British member."),
]),

("w8b", "Week 8 · power and the norm", [
 ("the two modes of power", "which comes first, the norm or the measuring", [
  ("discipline", "<b>encloses a space</b> and trains bodies one at a time against a norm written in advance. The plague town. The writing-first part is <b>normation</b>"),
  ("security", "works across a <b>population</b>, measuring first and deriving the norm from the distribution. Cases are allowed to occur; a better distribution is the aim. Smallpox inoculation"),
  ("both at once", "security did not replace discipline. Sovereignty, discipline and security all run in a modern state"),
 ]),
 ("biopower", "Foucault, 1977",
  "the mechanisms by which the <b>biological features of the species</b> became the object of a political strategy. From the 18th century."),
 ("discourse", "Barad, used by Tremain",
  "the historically specific <b>material conditions</b> deciding what counts as a statement, who may say it, and whose saying has force. Tests, licences, institutions, statutes. It is not talk."),
 ("genealogy", "history of the present",
  "asking <b>how</b> something became thinkable, never <b>why</b> we think it, since why grants a formed subject with reasons. The sentence: what exists did not always exist, the most obvious things were formed through a <b>fragile history</b>, and what was made can be unmade."),
 ("government", "16th century sense",
  "the <b>conduct of conduct</b>: any activity shaping conduct, yours or anybody's. Statutes, weight-loss programmes, therapy, rehab. The self-directed ones are <b>technologies of the self</b>."),
 ("nominalism", "hers",
  "the world does not arrive already divided into categories. She sets stars, photons and horses aside."),
 ("normal", "Hacking",
  "<i>norma</i> is a carpenter's square, so the first sense is perpendicular. Physiology: normal meant no pathological organ. <b>Broussais</b> inverts it, disease being excess or deficit of ordinary function, so the pathological becomes deviation. <b>Comte</b> generalises it. Usual or typical <b>after 1840</b>. It then carries the average <b>and</b> good health and our chosen destiny at once."),
 ("normalization, five operations", "",
  "compare, differentiate, hierarchise, homogenise, exclude."),
 ("power, as he has it", "three counterclaims",
  "it is <b>not possessed</b>, it is <b>productive</b> as well as repressive, and it comes from below as much as from above. A <b>power relation</b> acts <b>upon the actions of others</b>: inciting, inducing, seducing, making easier or more difficult. It needs a subject capable of acting, so freedom is its condition."),
 ("racism, in Foucault", "",
  "what normalizing power must become to use the old right to kill: split the population into sub-species, so killing becomes improving the race."),
]),

("w10a", "Week 10 · the chain, in order", [
 ("Bernier", "1684",
  "a three-page letter sorting all humanity by colour. Before him <i>race</i> meant a lineage. Key clause: black skin comes from their <b>sperm and blood</b>, so the cause is inside the body. His African women are <b>beautiful</b>, beating the Venus of the Palazzo Farnese. Written at Madame de la Sablière's salon."),
 ("Buffon", "1749",
  "splits the old small-and-thin stereotype: the meagre ones are <b>Moors</b>, filed among whites. Black Africans get a new body, <b>tall and plump</b>, simple and stupid. Cause: rich land and easy food, so a move would change them."),
 ("Le Romain", "Encyclopédie, 1750s",
  "adds <b>gluttony</b>, a deadly sin, so the eating becomes a choice and the eater blameworthy. The Encyclopédie turns travellers' tales into reference material."),
 ("Virey", "1801",
  "keeps Buffon's conclusions, swaps the cause for <b>black bile</b> inside the body, where no evidence reaches it. Also: the white forehead juts and the mouth draws back, as though made for thought; the reverse for the negro, made for <b>eating</b>."),
 ("Cuvier", "1815",
  "autopsies Sara Baartman, calls her hips and buttocks <b>principal deformities</b>, and records that her stomach <b>did not protrude excessively</b>. He expected it to."),
]),

("w10b", "Week 10 · fat and race", [
 ("1894", "New York Times, 16 Feb",
  "<i>Actually Starving!</i> A panic about <b>thinness</b> among the rich, written up as an epidemic. <b>Alcott</b> and <b>Kellogg</b> were publishing that American women were too thin, trained to feebleness and want of appetite. Washington Post 1888: English and German women weigh more."),
 ("1896", "Are Our Women Scrawny?",
  "stoutness never desirable <b>except among African savages</b>, said with no explanation and expected to be understood."),
 ("Baartman, Sara", "born 1789, died 1815",
  "born at the Cape, owned by Hendrik, displayed in Cape Town from 1806, taken to London in 1810 by the surgeon Dunlop as the <b>Hottentot Venus</b>."),
 ("double agent, race as a", "",
  "it disciplines black women and white women at once: one as the thing to avoid being, one as the one who must keep proving she is not it."),
 ("the order of the stages", "her argument",
  "race science and preaching, then fusion in the United States, then the medical campaign <b>last</b>, by about two centuries. A health explanation needs medicine first."),
 ("Sparrman", "the control",
  "the one writer who went to the Cape. Reported the <b>Khoikhoi</b> (southern Africa, called Hottentots) were slender <b>because short of food</b>. Nobody built on him."),
 ("the three features", "of the chain",
  "nobody went and looked; each borrows the last one's authority while changing the content; the claims track the <b>peak decades of the slave trade</b>."),
 ("the two-cause thesis", "",
  "two developments had to meet: <b>race science</b> tying fatness to greedy Africans, and <b>Protestantism</b> holding overeating ungodly. They fuse in the early 19th century US. <b>Bourdieu</b> gives taste as a class marker, <b>Foucault</b> the disciplining of bodies."),
 ("wasting in style", "Adele Clarke",
  "what fashionable women were doing in the 1890s, against medical advice."),
]),

("w11a", "Week 11 · what a mind could be", [
 ("the first fork", "how many kinds of substance", [
  ("dualism", "the mental and the physical are two real and separate kinds"),
  ("monism", "only one kind exists. Physicalists are monists; so is anyone who says it is all ideas"),
 ]),
 ("the four physicalist answers", "what a mental state <i>is</i>", [
  ("identity theory", "<b>is</b> a particular physical state of the brain. So no neocortex, no pain of our kind"),
  ("functionalism", "<b>is the role it plays</b>, what causes it and what it causes, material left open. The majority view"),
  ("eliminativism", "is nothing. The ordinary mental vocabulary picks out nothing real and should be replaced"),
  ("enactivism", "is a <b>dynamic relation between a living body and its environment</b>, so it is not inside the animal"),
 ]),
 ("cognition", "Andrews's definition",
  "the processes <b>mediating sensory input and behaviour</b>: memory, problem solving, navigation, reasoning, language."),
 ("multiply realisable", "from functionalism",
  "the same state can be <b>built of different materials</b>, since it is defined by its job. Hence the Turing test, the spiny fish made of something else, and pain in a fish with no neocortex."),
 ("neurodiversity and plasticity", "her two reasons",
  "differences in neural function are natural variation, and a brain changes through development, learning and injury. So <b>no one right way of being minded</b>, and no benchmark to score an animal against."),
 ("other minds, the problem of", "",
  "what justifies the step from <b>behaviour observed</b> to <b>mind concluded</b>. You see a hand and a face, never a mind."),
 ("what it is like", "Nagel, the bat",
  "grant every physical fact about echolocation and the <b>first-person</b> question stays open. Imagining behaving like a bat gives what it is like <b>for you</b>."),
]),

("w11b", "Week 11 · the four arguments, and the old ones", [
 ("the four arguments for other minds", "claim, then the objection", [
  ("analogy", "I have M and a mind; it has M; so probably a mind. <i>One case to generalise from, and M may be irrelevant</i>"),
  ("inference to the best explanation", "keep the candidate with the most explanatory power. <i>Best of the ones somebody thought of</i>"),
  ("evolutionary parsimony", "similar behaviour in close relatives, same cause. <i>Convergent evolution: a trait can arise twice</i>"),
  ("direct perception", "no inference is made at all; you see the excitement in the dog. <i>Jamieson: the problem is a leftover of dualism</i>"),
 ]),
 ("Aristotle's ladder", "Metaphysics A1",
  "sensation, memory, <b>hearing</b> (the rung dividing the teachable from the rest), experience, art, wisdom. The <b>man of experience</b> knows the <b>that</b>, from many cases; the <b>man of art</b> knows the <b>why</b>, the universal, and can <b>teach</b>. The <b>bee</b> is awkward: memory and skill, no hearing."),
 ("cross-modal perception", "",
  "an object taken in by touch and recognised later by sight, so what is held is tied to no one sense."),
 ("Descartes on animals", "",
  "no language, therefore no thought, therefore a machine. <b>Voltaire</b>: a dog plainly feels. <b>Hume</b>, the careful sceptic, <b>grants</b> animals reason."),
 ("scala naturae", "the ladder of nature",
  "God on top, then angels, humans, animals, plants, stones. Pre-Darwinian, and <b>calling a process lower needs it</b>. Darwin leaves a tree with no up."),
]),

("w12a", "Weeks 12 and 13 · reading an animal", [
 ("Dennett's three stances", "ways of predicting what a thing will do", [
  ("physical", "predict from <b>physics and chemistry</b>, what it is made of. Exact, slow, useless for a chess program"),
  ("design", "predict from <b>what it was built or evolved to do</b>, without opening it up. The chess program will make legal moves and try to win. It does not tell you <b>which</b> move"),
  ("intentional", "predict by treating it as a <b>rational agent</b> and working out what it ought to believe and want <b>in this position</b>. It takes your queen because that is the best move available. <b>Vervet monkeys</b>: three calls, three different escapes, each fitting its predator"),
 ]),
 ("the three terms, widest to narrowest", "2 December notes", [
  ("folk psychology", "reading others as <b>agents with goals</b>: identify the goal, predict the behaviour. Need <b>not</b> know what causes it. Four routes: theorising, direct perception, behaviour reading, situation reading"),
  ("theory of mind", "reading them <b>through beliefs and desires</b>, and how those cause behaviour"),
  ("mindreading", "attributing <b>one particular state</b> to a particular individual"),
 ]),
 ("animism", "Heider and Simmel, 1944",
  "attributing mind to things that have none. Two triangles and a circle on film, and everybody sees a bully and a rescue. The human default is <b>over</b>-attribution, so the work is subtraction."),
 ("anthropomorphism", "",
  "reading a human mental state into an animal. <b>Anthropofabulation</b>: comparing an animal against an inflated picture of what humans do. <b>Anecdotal anthropomorphism</b> is Romanes's two-step method: accept a story, then read the state off it by analogy with your own."),
 ("calibration", "",
  "checking a reading against a case where the answer is already known, then carrying it across to the case you cannot check."),
 ("confabulation", "Nisbett and Wilson",
  "sincerely producing a <b>false explanation of your own behaviour</b> without noticing. Identical stockings, the rightmost chosen, explained by the knit; position drove it and nobody mentioned it."),
 ("conspecific", "con + species",
  "a member of the same species. The rats free a trapped rat."),
 ("Marr's levels", "",
  "a system can be explained at the <b>computational</b> level, what it does, or the <b>implementation</b> level, what it is made of. An associative and a cognitive account may be answers at different levels, so they need not be rivals."),
 ("radical translation", "Quine",
  "a linguist meets a language with no dictionary. A rabbit runs, a speaker says <i>gavagai</i>. Nothing observable rules out <i>undetached rabbit part</i>, so evidence never fixes one meaning."),
 ("theory-theory", "Churchland",
  "folk psychology is a theory, so it can be <b>false</b> and replaced by neuroscience. <b>Heyes</b>: a bad instrument for animals. <b>Buckner's</b> reply names a two-step error: treating a heuristic as a theory, then condemning the practice for its failures."),
]),

("w12b", "Weeks 12 and 13 · the rules, and morality", [
 ("the three moral words", "what each one claims", [
  ("moral patient", "can be <b>wronged</b>, whatever it can do"),
  ("moral agent", "can act rightly or wrongly and be <b>held responsible</b>. <b>Korsgaard's</b> bar: acting <b>from</b> a reason, where merely acting <b>according to</b> one falls short"),
  ("moral subject", "<b>Rowlands</b>: acts <b>from</b> a moral emotion without being responsible for it. The middle term"),
 ]),
 ("the laboratory turn, in order", "each one a cure for the last", [
  ("Romanes, 1880s", "stories, with the state read off by analogy with his own, and no count of the times nothing happened"),
  ("law of effect", "<b>Thorndike, 1890s</b>. Many cats, many trials, all recorded. Escape time falls <b>gradually</b>, which is trial and error; insight would be a drop to near zero. Response binds when it brought <b>satisfaction</b>"),
  ("operant conditioning", "<b>Skinner</b>. Nobody sees satisfaction, so out it goes: a <b>reinforcer</b> is whatever makes a behaviour more frequent, a <b>punishment</b> whatever makes it less. Same finding, measurable words"),
  ("behaviourism", "the position those two built: keep only what two observers can both see. It threw out the mind with the bad evidence for it, and the cognitive turn had to put it back"),
 ]),
 ("Morgan's Canon, and what replaced it", "1890s onward", [
  ("the Canon", "do not read an animal as using complex human-like reasoning if a simpler mental process explains the behaviour. His words: no activity read as a <b>higher</b> psychological process if it can fairly be read as one <b>lower in the scale</b>, and the objection is about that word. <b>Tony the fox terrier</b> lifting the latch: perception of a liftable thing, or reasoning about latches"),
  ("Morgan's Challenge", "he meant the Canon to apply to <b>humans too</b>, which means watching your own mind work below self-aware reflection"),
  ("the objection", "nobody can say which of two processes is <b>lower</b> without using the word primitive, so the Canon licenses whichever answer you already wanted"),
  ("evidentialism", "<b>Fitzpatrick's</b> replacement: when the evidence gives no reason to prefer either, <b>say so and run a better experiment</b>. The Canon's job was to break the tie with a rule, and his point is that a tie is a result, and a rule that turns it into a verdict is hiding the gap. Treat animal minds like any other subject, with ordinary inference to the best explanation"),
 ]),
 ("naive normativity", "Andrews's move",
  "dropping the yes-or-no agency question for the question which capacities an animal has for recognising and enforcing a norm."),
 ("the restrainer experiment", "rats",
  "a free rat opens a tube holding a trapped one. Given chocolate chips too, it still opens and <b>shares</b>, ruling out the chocolate explanation. <b>Desert ants</b> rescue too, on a few hundred thousand neurons, so behaviour alone does not settle whether anything is felt. <b>de Waal</b>: the moral emotions are ancient."),
]),

("q3", "Part 3 · the critical response, written out", [
 ("the question", "1 or 2 sentences",
  "women are still a small minority at the top of the sciences, and the usual explanations treat this as a problem of fairness. I want to ask whether their absence also damages <b>what science is able to know</b>."),
 ("the framework", "1 or 2 sentences",
  "<b>Longino</b> on objectivity as a property of a community, not of a method or an individual, with <b>Intemann</b>&#8217;s feminist standpoint empiricism and <b>Sismondo</b>&#8217;s cumulative advantage for the mechanism."),
 ("", "", "Women are still a small minority at the top of the sciences. Most people explain this as unfairness: fewer jobs, fewer grants, less credit for the same work. I want to ask <b>whether science itself loses something when they are missing.</b>"),
 ("", "", "Helen Longino argues that objectivity belongs to a community. One researcher cannot check their own assumptions, because they cannot see them, and a method does not check them either (run a badly designed experiment twice and it gives you the same wrong answer twice). Only people who do not share an assumption can find it. So Longino puts four conditions on a community:"),
 ("", "", "<b>1.</b> there are public places to criticise, <b>2.</b> criticism actually changes something, <b>3.</b> everyone judges claims by shared standards, and <b>4.</b> intellectual authority is spread equally."),
 ("", "", "Sismondo describes an unofficial PhD programme running beside the official one: who one hangs out with defines whether they&#8217;ll get access to the unpublished science. He quotes a woman doctoral student. Although she was invited to parties with the rest, if someone came in asking what drying agent to use to clean up THF, they would never ask her."),
 ("", "", "The student was in the room and people talked to her all evening. Nobody put a chemistry question to her in four years, so nobody ever found out whether she would have caught their mistake. Women are further from the networks that carry unpublished work, so they are reading way later what the men have already discussed, and arriving late to an argument is the easiest way to not take part in it and be dismissed."),
 ("", "", "Everyone in that chemistry department behaved normally. They invited her, they drank with her, they talked to her all evening, and over four years not one of them asked her anything about chemistry. Sismondo&#8217;s cumulative advantage explains how. The Swedish Medical Research Council scored applicants for postdoctoral fellowships, and a woman applying for that fellowship had to publish about three papers for every one a man published, just to be scored as his equal."),
 ("", "", "Intemann&#8217;s answer is that people in different social positions notice different things, so who gets hired into a field decides which questions anybody thinks to ask, and a question nobody asks collects no data. Take langurs, for example. Men had watched langurs for years and counted conceptions, which made a female mating with several males look like waste. Hrdy and the women who went out with her watched the females instead, and found that a male who thinks he might be the father will protect her infant, so a female who mates with four males has four males with a reason to protect her child."),
 ("", "", "Someone will object that this makes truth depend on who is the observer. It does not. The langurs behaved the same way before anyone watched them and after, and the data were lying there to be collected. What the composition of the field decided was which question anybody thought to ask."),
 ("", "", "This is also my objection to the pipeline. A pipe leaks at its joints, so the metaphor sends everyone to count the women who left. Being invited to the parties for the doctoral student did not leak her out. She stayed, she finished her doctorate, and the chemistry she might have corrected was lost all the same."),
 ("", "", "So the answer is yes, the science does lose something when different parts of society are missing."),
 ("", "", "Keeping women out of the informal life of a laboratory wrongs them, and it also costs the laboratory the criticism and objectivity."),
]),
]

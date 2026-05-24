---
## Page 1

How to write research papers for
Computer Science?
Lecture 5 Get Started
Qingyao Ai

---
## Page 2

Outline
How to start writing?
}
} Create outline
} Main arguments vs. technical details
How to evaluate an outline?
}
} Clarity
} Logically flawless
} Consistent
} Coherence
} Excitement
How to extend outlines to actual papers?
}
} First draft -> fast, recall
} Second+ draft -> careful, precision

---
## Page 3

Recall that …
Why we write research papers…
}
To accumulate knowledge.
}
To introduce scientific discovery or contribution to others.
}
} “For an idea to survive, other scientists must be persuaded of its relevance and
correctness”
…
}
Suppose that we have finished the basic experiments and analysis, then how
}
do we start writing a paper?

---
## Page 4

First Thing First: Write an Outline
What is an outline?
}
} Outline is the logic frame of the paper.
} It simply describes the main arguments and logics, but not the technical details.

---
## Page 5

Main arguments vs. Technical Details
What are Main Arguments?
}
} Key knowledge/ideas we want to convey.
} Usually abstractive
} “How to construct learning-to-rank models with implicit feedback data is important for IR”…
What areTechnical Details?
}
} Technical information that doesn’t affect whether the reviewers can understand the
main arguments.
} Usually detailed numbers/settings about the models and experiments.
} “We use a 3-layer feedforward network with 256 neurons in each hidden layer to build….”

---
## Page 6

Let’s do it!
Let’s check about some examples:
}
} Introduction
} Methods
} Experiments

---
## Page 7

Let’s do it!
Outline for introduction:
}
} The most important outline in a paper
} Contains all major arguments.
} All arguments are linked with solid logics
} The most detailed outline!

---
## Page 8

F☒i
I
r
n
s
thi
t
s pa
T
per ,
h
w
i
e
n
pro
g
pos e
F
unc
i
e
r
rtai
s
nty
t
- b
:
ase d
W
- - -
rite an Outline
the observation is that more feedback → more certain
Outline for introduction:
} less feedback → less certain ③ controversial → directly use destructive
} The most important outline in a paper
①
10/21 noisy → position bbhas lthaesest
① } R C an o kin n g taatinscoraell→majoamronga a r l g l , um LTR enist p s o . pular .
t
} All arguments are linked with solid logics severe ← without proper treatment
Data hungry ← recent advanced a lot not optimize relevance but blas
1-
as
cathodefeedback
is expensive
→ tmplhcke feedbook ② Expiration bias
,
strengthen or create bias
t user Entrance: with top res [selection thees )
Favor
labels unbiased learning naturally results that have been shown before
use as
,
t
difficulty to solve
② Eels goal , Why not features ? → Indeed click as feature collection bias self - inforece model bias Hae already exist ,
due good & but also create new bias ns.nch as favor old teens over neutron
,
t mono peally
when adeqta always show unexplored
clicks . ← Ingenue studies teems ④ problem above new araintimg and export
even areenough g ,
t ① harm relevance ④ Specifically it we propose to resolve noise in click features
Industry search/recommendation use click as features ②dont know when to with count"" tease affine function and discuss multiple
.
stop method to incorporated debiase behavior features into LTKmodel
② We propose to solve exploration bias in LTR which an uncertain
↳
To solve obese problem we propose a novel learning algorwehby dynamatedy
,
explore item based
the infinitum
experiment

---
## Page 9

Let’s do it!
Outline for Methods:
}
} An outline describing how we develop the idea of the methods
} Problem formulation/analysis -> Method overview -> Method details

---
## Page 10

10/27 In Problem Formulation
First Thing First: Write an Outline
① LTR features models
, , 2. Representing chick feature
as
}②
Ouretlelvainncee fcolicrk Methods:
no
Inthis erection we describe how to derive Xb from di
click ,
} Anaossuumpttlioinne describing how we deve sq l e o ie p ffkc th ④ e how id to ea cre o ate f t u h nbi e ased m fe e atu t r h e o fr d om s biased clink
② }prePvioruos w b o l rk eomnly ofno c r lic m k u lab l e a ls tion/analysis -> Method ⑦ o ho v w e t r o viinecorwporat-e> beh M avior e fe t at h ure oidn dexeisttinagil L s TR
,
now features not only bias but also exploration bkas
, ,
behavior feature ① Club collection and feature update
2. Representing User Feedback features not realistic to do oupdate too often
as
① Unbiased feature every time period , collect clicks aompttl feature , update model
② feature incorporation 11/1 Uncertainty Online tanning rank
② Mubiase dkck feature - aware to
⑨awhile MLTR not exploration bins
3- Uncertainty -aware Ranking Exploration naive , Plot) click/ impression , biased'exploration bias , is data blues -caused , by model
① Ranking exploration with UCB Inspired by ULTK , affine s y im et ilar sé c le o t n ie c o ep n t bha i s s c s a e u le s c ed tion be b u ia se s r . an - d - li - mited neefaee
canbe solved by independent feature dhetiebntkun
②
uncertainty Estimation bn to solve ① What to explorate ②How to explore
, .. .
① Exploration whth UCB
③ feature
incorporation
define UCB
behavior
a.non- UCB 'm ranking
b- behaviour → overfit
independence
c.
② Uncertainty Estimation
model-based
feedback based
-

---
## Page 11

Let’s do it!
Outline for Experiments:
}
} Standard process
} Experimental setup
} Dataset
} Baseline
} Implementation details
} Experimental results
} Research questions
} Consistent and Coherent with previous arguments in introduction and methods

---
## Page 12

Logically Flawless: Consistent
What does it mean to be consistent?
}
} Early arguments should match late arguments
} Early arguments should be supported by late arguments
} Never write groundless arguments. Experiments
Results
showing that
Introduction
our method is
X
good at B
Our method
Results
can solve
⎷ showing that
problem A
our method is
good at A
?
….
Results
showing that
baseline is bad
….
at A

---
## Page 13

Logically Flawless: Coherence
What does it mean to be coherent?
}
} All arguments/sentences are connected logically.
} No missing parts between two connected arguments/sentences
} Common errors:
Missing some logical components
¨
Missing descriptions of a new concept/phrase
¨
¨ It is the reviewers who decide whether a concept/phrase is new or not,not the writer
¨ Reviewer usually are NOT knowledgeable!
Implicit
What the hell?
We need to
feedback is
X build click
important for
models.
IR
Emm, sounds reasonable
Yet,clicks ⎷ To use clicks,we
Clicks are
could be need to
popular
noisy For example, understand how
implicit
clicks could
it’s generated and
feedback in IR
suffer from bias
biased.
like position bias

---
## Page 14

Excitement
Optional, not required in all papers
}
} However, great papers almost always have exciting points
} More related to the content instead of writing.
} Yet, good writing may make content looks more exciting.
People love good stories, and people love surprises (in most cases)
}
} The more difficult/unlikely for a hypothesis to be true, the more surprising it would
be if you can prove it.
Make the hypothesis looks difficult, but in a reasonable scope
}
} Analyze the problem in deep.
} Discuss why existing work cannot solve the problem
} …

---
## Page 15

Finally, How to Extend an Outline to a Paper?
Goal
}
} Extending logical flows with detailed content
First draft
}
} Fast writing
} Recall-oriented writing
Second Draft
}
} Careful writing
} Precision-oriented writing

---
## Page 16

First draft
Finish it as quick as possible.
}
Mind the content, not the languages.
}
} Use whatever sentences that can convey the arguments and ideas correctly and
clearly, no need to be perfect.
} However, the logic frame should always be clear and solid
Bottom line
}
} Put all content into the paper following logical orders.
} Leave the fine-tuning of sentences and language to the second draft.

---
## Page 17

Second draft
Finish it as careful as possible.
}
Mind both the content and the languages.
}
} After writing the first draft, you should have a clear understanding about the structure
and potential problems in the paper.
} Fix those problems in the second draft.
} Also, make language smooth in the second draft
} Double check about grammar errors with tools
} E.g. Grammarly
} Use https://netspeak.org to check whether a phrase or word is commonly used. If not, better to
replace it
Bottom line
}
} Fix all possible logic flaws in the first draft.
} Fix all language problems in the first draft.
} The second draft should be submittable.

---
## Page 18

How to write papers with advisors?
Before actually writing the paper
}
q Finish the outline first and discuss it with your advisors.
q You may need to iterate the outline for a couple of time with your advisors.
q Make sure that everybody is onboard with the outline.
q Never start writing before you have an outline, or you could waste a lot time in
writing.
Once you have a reasonable outline
}
q Start writing the first draft.
q Revise the outline if necessary (also, discuss with your advisors if needed).
q Finish the first draft and, if possible, leave it there for a couple of days.
q If you start the second draft immediately after the first one,it could be difficult for you to
discover the problems in it,especially for the problems in logics.
q Start revising and finish the second draft.
Once the second draft is finished, send it to your advisors/collaborators for
}
more comments and suggestions.

---
## Page 19

General Timeline
If you haven’t successfully finished writing a paper all by yourselves
}
} Ideally, you should start the writing process (e.g., start drafting the outline) 6 weeks
before the deadline.
} 0.5-1 week for outline
} 2 week for first draft.
} 1 week for second draft
} 1 week for advisors and collaborators
} 1 week for final revision.
} Note that it’s not necessary (actually it’s not common) to start writing only after all
experiments are finished.
} In many cases,the outline of the paper is developed simultaneously with the running of
experiments.
} In the worst case, at least start writing 4 weeks before the deadline

---
## Page 20

General Timeline
Even if you are an experienced writer
}
} Please start as early as possible
} For me, 4 weeks would be the best.
Never be confused by others, take your own pace
}
} Surprised by people who write paper in one week?
} Possible,especially for some special research areas and conferences
} Is that good? Not likely,or at least not likely for top-tier IR conferences
} When talking about influence,quality is always more important than quantity
Writing skills are important not just for publishing papers.
}
Thinking about how to help people understand your research and
}
contribution could be fun!

---
## Page 21

Q&A
Read the book:
}
https://pingpong.chalmers.se/public/pp/public_courses/course08583/published/
1510227352918/resourceId/4156227/content/Zobel%20-
%20Writing%20for%20computer%20science%203rd%20edition.pdf
or the short version
https://yosnex.files.wordpress.com/2015/11/ref-3-writing-for-computer-
science.pdf